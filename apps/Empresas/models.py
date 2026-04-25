
from django.db import models
from apps.adminEmpresas.models import EmpresaAdmin  

class Empresa(models.Model):
    empresa_admin = models.OneToOneField(EmpresaAdmin, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100, unique=True)  
    numero_registro = models.CharField(max_length=50, unique=True)
    nit_legal = models.CharField(max_length=50, unique=True)
    contacto = models.CharField(max_length=100, unique=True)
    correo = models.EmailField()
    direccion = models.CharField(max_length=255)

    def __str__(self):
        return self.nombre
    
