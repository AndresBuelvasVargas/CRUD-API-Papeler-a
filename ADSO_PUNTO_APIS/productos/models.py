from django.db import models

class Producto(models.Model):
    ProductoID = models.AutoField(primary_key=True)
    Nombre = models.CharField(max_length=100)
    Descripcion = models.TextField(blank=True, null=True)
    PrecioUnitario = models.DecimalField(max_digits=10, decimal_places=2)
    Stock = models.IntegerField(default=0)

    class Meta:
        db_table = 'Productos'
