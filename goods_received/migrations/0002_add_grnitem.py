"""Add GRNItem model to store GRN items

Generated manually to persist item lines for GoodsReceivedNote
"""
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('goods_received', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='GRNItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('description', models.TextField(blank=True)),
                ('unit', models.CharField(blank=True, max_length=64)),
                ('poQty', models.FloatField(default=0)),
                ('receivedQty', models.FloatField(default=0)),
                ('grn', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items', to='goods_received.goodsreceivednote')),
            ],
        ),
    ]
