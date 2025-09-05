from django.db import models


class Productos(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    imagen = models.URLField(max_length=500)
    stock = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.nombre

class Factura(models.Model):
    cliente = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    ciudad = models.CharField(max_length=100)
    telefono = models.CharField(max_length=30)
    email = models.EmailField()
    total = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)
    productos = models.TextField()  

    def __str__(self):
        return f"Factura {self.id} - {self.cliente}"




