
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from .forms import EmpresaAdminForm
from .models import EmpresaAdmin
from apps.Empresas.models import Empresa

def registrar_admin(request):
    if request.method == 'POST':
        form = EmpresaAdminForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Registrado con éxito!')
            return redirect('login_admin')
        messages.error(request, 'Hubo errores en el formulario.')
    else:
        form = EmpresaAdminForm()
    
    return render(request, 'adminEmpresas/RegAdminEmpresa.html', {'form': form})
    


def recepcion(request):
     if 'empresa_admin_id' not in request.session:
         return redirect('login_admin')
    
     try:
         admin = EmpresaAdmin.objects.get(id=request.session['empresa_admin_id'])
     except EmpresaAdmin.DoesNotExist:
         return redirect('logout_admin')

     return render(request, 'adminEmpresas/PaginaRecepcion.html', {'admin': admin})

def login_admin(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            admin = EmpresaAdmin.objects.get(email=email)
            if check_password(password, admin.contraseña):
                
                request.session['empresa_admin_id'] = admin.id

                
                if Empresa.objects.filter(empresa_admin=admin).exists():
                    return redirect('administracion_empresa')  
                else:
                    return redirect('completar_datos_empresa') 
            else:
                messages.error(request, 'Contraseña Incorrecta')
        except EmpresaAdmin.DoesNotExist:
            messages.error(request, 'No existe una cuenta con ese correo')

    return render(request, 'adminEmpresas/LoginAdminEmpresa.html')


def logout_admin(request):
    request.session.flush()
    return redirect('inicio')

