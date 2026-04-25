
from django.db import models

class EmpresaAdmin(models.Model):
    nombre = models.CharField(max_length=20)
    apellido = models.CharField(max_length=20)
    
    nombre_empresa = models.CharField(max_length=150, unique=True)
    telefono = models.CharField(max_length=13, unique=True)
    email = models.EmailField(unique=True)
    contraseña = models.CharField(max_length=128)


    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.nombre_empresa}"



