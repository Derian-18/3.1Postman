from django.db import models

# Create your models here.
class Pizza(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    precio_base = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return self.nombre  