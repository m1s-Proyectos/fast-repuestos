
from django.urls import path
from .views import (
    completar_datos_empresa,
    administracion_empresa,
    gestion_empresa,
    editar_empresa,
    eliminar_empresa,
)

urlpatterns = [
    path('completar-datos-empresa/', completar_datos_empresa, name='completar_datos_empresa'),
    path('administracion/', administracion_empresa, name='administracion_empresa'),
  
    path('editar/', editar_empresa, name='editar_empresa'),
    path('eliminar/', eliminar_empresa, name='eliminar_empresa'),
    path('gestion-empresa/<int:empresa_id>/', gestion_empresa, name='gestion_empresa'),
   
]