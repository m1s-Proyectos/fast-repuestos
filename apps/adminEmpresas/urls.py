
from django.urls import  path
from . import views

urlpatterns = [
    path('registrar-admin/', views.registrar_admin, name='registrar_admin'),
    path('login/', views.login_admin, name='login_admin'),
    path('recepcion/', views.recepcion, name='recepcion'),
    path('logout/', views.logout_admin, name='logout_admin'),  
]
