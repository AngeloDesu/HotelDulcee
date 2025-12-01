from django.db import models


# Placeholder GRN models — implement fields as needed later
class GoodsReceivedNote(models.Model):
    no = models.CharField(max_length=64)
    date = models.DateField()
    linked_po = models.CharField(max_length=64, blank=True, null=True)
    received_by = models.CharField(max_length=128, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"GRN {self.no}"


class GRNItem(models.Model):
    grn = models.ForeignKey(GoodsReceivedNote, related_name='items', on_delete=models.CASCADE)
    description = models.TextField(blank=True)
    unit = models.CharField(max_length=64, blank=True)
    poQty = models.FloatField(default=0)
    receivedQty = models.FloatField(default=0)

    def __str__(self):
        return f"{self.description} ({self.receivedQty})"
