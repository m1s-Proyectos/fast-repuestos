

from django.urls import path
from . import views

urlpatterns = [
    path('buscar/', views.buscar_repuestos, name='buscar_repuestos'),
    path('repuesto/<int:repuesto_id>/', views.detalle_repuesto, name='detalle_repuesto'),
    path('oferta-externa/<int:oferta_id>/ir/', views.ir_oferta_externa, name='ir_oferta_externa'),
]
