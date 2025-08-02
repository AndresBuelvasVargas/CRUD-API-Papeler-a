from django.db import models

class Cliente(models.Model):
    ClienteID = models.BigAutoField(primary_key=True) # Primary Key
    Nombre = models.CharField(max_length=100)
    Direccion = models.CharField(max_length=200)
    Telefono = models.CharField(max_length=15, unique=True)
    Email = models.EmailField(max_length=100, unique=True)
    
    class Meta:
        managed = False
        db_table = 'Cliente'


