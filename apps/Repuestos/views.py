#apps/Repuestos/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .forms import RepuestoForm
from .models import Repuesto
from apps.Empresas.models import Empresa
from .forms import FiltroRepuestosForm



def agregar_repuesto(request, empresa_id):
     empresa = get_object_or_404(Empresa, id=empresa_id)
     if request.method == 'POST':
         form = RepuestoForm(request.POST, request.FILES)
         if form.is_valid():
             repuesto = form.save(commit=False)
             repuesto.empresa = empresa
             repuesto.save()
             return redirect('ver_repuestos', empresa_id=empresa.id)
     else:
         form = RepuestoForm()
     return render(request, 'Repuestos/agregar_repuesto.html', {'form': form, 'empresa': empresa})



def ver_repuestos(request, empresa_id):
    empresa = get_object_or_404(Empresa, id=empresa_id)
    form = FiltroRepuestosForm(request.GET or None)
    
    repuestos = Repuesto.objects.filter(empresa=empresa)
    buscando = False

    if form.is_valid():
        nombre = form.cleaned_data.get('nombre')
        categoria = form.cleaned_data.get('categoria')

        if nombre or categoria:
            buscando = True

        if nombre:
            repuestos = repuestos.filter(catalogo_repuesto__nombre__icontains=nombre)
        if categoria:
            repuestos = repuestos.filter(catalogo_repuesto__categoria=categoria)

    sin_repuestos = not Repuesto.objects.filter(empresa=empresa).exists()
    sin_resultados = buscando and not repuestos.exists()

    context = {
        'empresa': empresa,
        'form': form,
        'repuestos': repuestos,
        'sin_repuestos': sin_repuestos,
        'sin_resultados': sin_resultados,
    }
    return render(request, 'Repuestos/ver_repuestos.html', context)

def editar_repuesto(request, repuesto_id):
    repuesto = get_object_or_404(Repuesto, id=repuesto_id)
    empresa = repuesto.empresa  # Asegúrate de que el modelo Repuesto tenga una FK a Empresa

    if request.method == 'POST':
        form = RepuestoForm(request.POST, request.FILES, instance=repuesto)
        if form.is_valid():
            form.save()
            return redirect('ver_repuestos', empresa_id=empresa.id)
    else:
        form = RepuestoForm(instance=repuesto)

    return render(request, 'Repuestos/editar_repuesto.html', {
        'form': form,
        'empresa': empresa  # ← esto es clave para que funcione {% url 'ver_repuestos' empresa.id %}
    })

def eliminar_repuesto(request, repuesto_id):
    repuesto = get_object_or_404(Repuesto, id=repuesto_id)
    empresa_id = repuesto.empresa.id
    repuesto.delete()
    return redirect('ver_repuestos', empresa_id=empresa_id)