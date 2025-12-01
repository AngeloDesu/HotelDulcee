from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.forms.models import model_to_dict
import json
from .models import GoodsReceivedNote, GRNItem


def serialize_grn(g):
    data = model_to_dict(g, exclude=['created_at'])
    # include related items
    try:
        data['items'] = [model_to_dict(it, exclude=[]) for it in g.items.all()]
    except Exception:
        data['items'] = []
    return data


@csrf_exempt
def grn_list(request):
    if request.method == 'GET':
        q = GoodsReceivedNote.objects.all().order_by('-id')
        return JsonResponse([serialize_grn(p) for p in q], safe=False)
    if request.method == 'POST':
        try:
            payload = json.loads(request.body.decode('utf-8'))
        except Exception as e:
            return JsonResponse({'error': f'Invalid JSON: {str(e)}'}, status=400)
        
        g = GoodsReceivedNote.objects.create(
            no=payload.get('no',''),
            date=payload.get('date'),
            linked_po=payload.get('linked_po',''),
            received_by=payload.get('received_by','')
        )
        # create items if provided
        for it in payload.get('items', []):
            # support both camelCase keys and lower-case
            GRNItem.objects.create(
                grn=g,
                description=it.get('description',''),
                unit=it.get('unit',''),
                poQty=it.get('poQty') or it.get('poqty') or 0,
                receivedQty=it.get('receivedQty') or it.get('received_qty') or it.get('rec') or 0,
            )
        return JsonResponse(serialize_grn(g), status=201)
    return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def grn_detail(request, pk):
    grn = get_object_or_404(GoodsReceivedNote, pk=pk)
    if request.method == 'GET':
        return JsonResponse(serialize_grn(grn))
    if request.method == 'DELETE':
        grn.delete()
        return JsonResponse({'deleted': True})
    # Support partial/full update via JSON payload (PATCH/PUT)
    if request.method in ('PUT', 'PATCH'):
        try:
            payload = json.loads(request.body.decode('utf-8'))
        except Exception as e:
            return JsonResponse({'error': f'Invalid JSON: {str(e)}'}, status=400)

        # update simple fields
        for field in ('no', 'date', 'linked_po', 'received_by'):
            if field in payload:
                setattr(grn, field, payload.get(field))
        grn.save()

        # replace items if provided
        if 'items' in payload:
            grn.items.all().delete()
            for it in payload.get('items', []):
                GRNItem.objects.create(
                    grn=grn,
                    description=it.get('description',''),
                    unit=it.get('unit',''),
                    poQty=it.get('poQty') or it.get('poqty') or 0,
                    receivedQty=it.get('receivedQty') or it.get('received_qty') or it.get('rec') or 0,
                )

        return JsonResponse(serialize_grn(grn))
    return JsonResponse({'error': 'Method not allowed'}, status=405)
