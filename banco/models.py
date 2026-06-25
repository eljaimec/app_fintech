from django.db import models

# Aquí va la definición de sus tablas.

class Cuenta(models.Model):
    usuario = models.CharField(max_length=12)
    contrasena = models.CharField(max_length=12)
    saldo = models.DecimalField(max_digits=20, decimal_places=2)

    def __str__(self):
        return self.usuario
    
    