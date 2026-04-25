

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import IntegrityError
from .forms import EmpresaExtraDataForm, EmpresaForm
from apps.adminEmpresas.models import EmpresaAdmin
from .models import Empresa


def get_empresa_admin_from_session(request):
    admin_id = request.session.get('empresa_admin_id')
    if not admin_id:
        messages.error(request, 'Debe iniciar sesión como administrador de empresa.')
        return None
    return get_object_or_404(EmpresaAdmin, id=admin_id)

def completar_datos_empresa(request):
    admin = get_empresa_admin_from_session(request)
    if not admin:
        return redirect('login_admin')

    if Empresa.objects.filter(empresa_admin=admin).exists():
        return redirect('administracion_empresa')

    if request.method == 'POST':
        form = EmpresaExtraDataForm(request.POST, initial={'correo': admin.email})
        if form.is_valid():
            try:
                Empresa.objects.create(
                    empresa_admin=admin,
                    nombre=admin.nombre_empresa,
                    numero_registro=form.cleaned_data['numero_registro'],
                    nit_legal=form.cleaned_data['nit_legal'],
                    contacto=form.cleaned_data['contacto'],
                    correo=admin.email,
                    direccion=form.cleaned_data['direccion'],
                )
                messages.success(request, '¡Empresa registrada exitosamente!')
                return redirect('administracion_empresa')
            except IntegrityError:
                messages.error(request, 'No se pudo registrar la empresa. Verifica si ya existe información registrada.')
        else:
            messages.error(request, 'Corrige los errores del formulario.')
    else:
        form = EmpresaExtraDataForm(initial={'correo': admin.email})

    return render(request, 'Empresas/RegEmpresa.html', {'form': form})

def administracion_empresa(request):
    admin = get_empresa_admin_from_session(request)
    if not admin:
        return redirect('login_admin')

    try:
        empresa = Empresa.objects.get(empresa_admin=admin)
    except Empresa.DoesNotExist:
        return redirect('completar_datos_empresa')

    return render(request, 'Empresas/AdministracionEmpresa.html', {'empresa': empresa})

def gestion_empresa(request, empresa_id):
    admin = get_empresa_admin_from_session(request)
    if not admin:
        return redirect('login_admin')

    try:
        empresa = Empresa.objects.get(empresa_admin=admin)
    except Empresa.DoesNotExist:
        return redirect('completar_datos_empresa')

    return render(request, 'Empresas/gestionEmpresa.html', {'empresa': empresa})

def editar_empresa(request):
    admin = get_empresa_admin_from_session(request)
    if not admin:
        return redirect('login_admin')

    empresa = get_object_or_404(Empresa, empresa_admin=admin)

    if request.method == 'POST':
        form = EmpresaForm(request.POST, instance=empresa)
        if form.is_valid():
            form.save()
            messages.success(request, 'Los datos de la empresa han sido actualizados correctamente.')
            return redirect('administracion_empresa')
    else:
        form = EmpresaForm(instance=empresa)

    return render(request, 'Empresas/EditarEmpresa.html', {'form': form})

def eliminar_empresa(request):
    admin = get_empresa_admin_from_session(request)
    if not admin:
        return redirect('login_admin')

    empresa = get_object_or_404(Empresa, empresa_admin=admin)

    if request.method == 'POST':
        empresa.delete()
        messages.success(request, 'La empresa ha sido eliminada correctamente.')
        return redirect('completar_datos_empresa')

    return render(request, 'Empresas/EliminarEmpresaConfirmacion.html', {'empresa': empresa})


