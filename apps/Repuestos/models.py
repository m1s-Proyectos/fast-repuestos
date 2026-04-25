from django.db import models
from django.db.models.functions import Lower
from apps.Empresas.models import Empresa


class Categoria(models.Model):
    nombre = models.CharField(max_length=100)

    class Meta:
        db_table = "categorias"

    def __str__(self):
        return self.nombre


class CatalogoRepuesto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    marca = models.CharField(max_length=100)
    modelo_compatible = models.TextField()

    class Meta:
        db_table = "catalogo_repuestos"
        constraints = [
            models.UniqueConstraint(
                Lower("nombre"),
                Lower("marca"),
                name="uq_catalogo_repuestos_nombre_marca_ci",
            ),
        ]

    def __str__(self):
        return f"{self.nombre} - {self.marca}"


class Repuesto(models.Model):

    empresa = models.ForeignKey(
        Empresa,
        on_delete=models.CASCADE
    )

    catalogo_repuesto = models.ForeignKey(
        CatalogoRepuesto,
        on_delete=models.CASCADE
    )

    descripcion_empaquetado = models.TextField()

    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    imagen = models.ImageField(
        upload_to="repuestos/",
        null=True,
        blank=True
    )

    stock = models.IntegerField(default=0)

    class Meta:
        db_table = "repuesto_empresa"

    def __str__(self):
        return f"{self.catalogo_repuesto.nombre} - {self.empresa.nombre}"


class Pais(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    codigo_iso2 = models.CharField(max_length=2, unique=True)

    class Meta:
        db_table = "paises"

    def __str__(self):
        return f"{self.nombre} ({self.codigo_iso2})"


class TiendaExterna(models.Model):
    nombre = models.CharField(max_length=150, unique=True)
    dominio = models.CharField(max_length=255, unique=True)
    url_base = models.URLField(max_length=500)
    pais = models.ForeignKey(Pais, on_delete=models.CASCADE, related_name="tiendas")
    activa = models.BooleanField(default=True)

    class Meta:
        db_table = "tiendas_externas"

    def __str__(self):
        return f"{self.nombre} - {self.pais.nombre}"


class OfertaExterna(models.Model):
    catalogo_repuesto = models.ForeignKey(
        CatalogoRepuesto,
        on_delete=models.CASCADE,
        related_name="ofertas_externas",
    )
    tienda = models.ForeignKey(
        TiendaExterna,
        on_delete=models.CASCADE,
        related_name="ofertas",
    )
    titulo_externo = models.CharField(max_length=255)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    moneda = models.CharField(max_length=10, default="USD")
    url_producto = models.URLField(max_length=1000)
    disponibilidad = models.CharField(max_length=30, default="disponible")
    ultima_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "ofertas_externas"
        constraints = [
            models.UniqueConstraint(
                fields=["tienda", "url_producto"],
                name="uq_oferta_externa_tienda_url",
            ),
        ]

    def __str__(self):
        return f"{self.catalogo_repuesto.nombre} - {self.tienda.nombre}"


class ClickSalida(models.Model):
    oferta_externa = models.ForeignKey(
        OfertaExterna,
        on_delete=models.CASCADE,
        related_name="clicks",
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    ip = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    referer = models.TextField(blank=True)

    class Meta:
        db_table = "clicks_salida"