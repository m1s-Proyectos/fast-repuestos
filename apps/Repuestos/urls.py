# Repuestos/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('empresa/<int:empresa_id>/agregar/', views.agregar_repuesto, name='agregar_repuesto'),
    path('empresa/<int:empresa_id>/repuestos/', views.ver_repuestos, name='ver_repuestos'),
    path('editar/<int:repuesto_id>/', views.editar_repuesto, name='editar_repuesto'),
    path('eliminar/<int:repuesto_id>/', views.eliminar_repuesto, name='eliminar_repuesto'),
]


