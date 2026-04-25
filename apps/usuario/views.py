from django.contrib.postgres.search import TrigramSimilarity
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from apps.Repuestos.models import (
    CatalogoRepuesto,
    Categoria,
    ClickSalida,
    OfertaExterna,
    Pais,
    Repuesto,
)


def buscar_repuestos(request):
    q = request.GET.get('q', '')
    categoria_id = request.GET.get('categoria')
    marca = request.GET.get('marca')
    modelo = request.GET.get('modelo')
    precio_max = request.GET.get('precio_max')
    pais_id = request.GET.get('pais')
    fuente = request.GET.get('fuente', 'all')

    repuestos_locales = Repuesto.objects.select_related('catalogo_repuesto', 'empresa').all()
    ofertas_externas = OfertaExterna.objects.select_related(
        'catalogo_repuesto',
        'tienda',
        'tienda__pais',
    ).filter(tienda__activa=True)

    if q:
        repuestos_locales = repuestos_locales.annotate(
            similarity=TrigramSimilarity('catalogo_repuesto__nombre', q)
        ).filter(similarity__gt=0.2).order_by('-similarity')
        ofertas_externas = ofertas_externas.filter(
            Q(catalogo_repuesto__nombre__icontains=q)
            | Q(catalogo_repuesto__marca__icontains=q)
            | Q(titulo_externo__icontains=q)
        )

    if categoria_id:
        repuestos_locales = repuestos_locales.filter(catalogo_repuesto__categoria_id=categoria_id)
        ofertas_externas = ofertas_externas.filter(catalogo_repuesto__categoria_id=categoria_id)

    if marca:
        repuestos_locales = repuestos_locales.filter(catalogo_repuesto__marca__iexact=marca)
        ofertas_externas = ofertas_externas.filter(catalogo_repuesto__marca__iexact=marca)

    if modelo:
        repuestos_locales = repuestos_locales.filter(catalogo_repuesto__modelo_compatible__icontains=modelo)
        ofertas_externas = ofertas_externas.filter(catalogo_repuesto__modelo_compatible__icontains=modelo)

    if precio_max:
        try:
            precio_max_value = float(precio_max)
            repuestos_locales = repuestos_locales.filter(precio__lte=precio_max_value)
            ofertas_externas = ofertas_externas.filter(precio__lte=precio_max_value)
        except ValueError:
            pass

    if pais_id:
        ofertas_externas = ofertas_externas.filter(tienda__pais_id=pais_id)
        if fuente == 'all':
            repuestos_locales = repuestos_locales.none()

    if fuente == 'local':
        ofertas_externas = ofertas_externas.none()
    elif fuente == 'external':
        repuestos_locales = repuestos_locales.none()

    categorias = Categoria.objects.all()
    marcas = CatalogoRepuesto.objects.values_list('marca', flat=True).distinct().order_by('marca')
    modelos = CatalogoRepuesto.objects.values_list('modelo_compatible', flat=True).distinct().order_by('modelo_compatible')
    paises = Pais.objects.all().order_by('nombre')

    resultados = []
    for repuesto in repuestos_locales:
        resultados.append({
            'tipo': 'local',
            'id': repuesto.id,
            'nombre': repuesto.catalogo_repuesto.nombre,
            'marca': repuesto.catalogo_repuesto.marca,
            'precio': repuesto.precio,
            'moneda': 'USD',
            'proveedor': repuesto.empresa.nombre,
            'pais': 'N/A',
            'imagen_url': repuesto.imagen.url if repuesto.imagen else '',
        })

    for oferta in ofertas_externas:
        resultados.append({
            'tipo': 'externa',
            'id': oferta.id,
            'nombre': oferta.catalogo_repuesto.nombre,
            'marca': oferta.catalogo_repuesto.marca,
            'precio': oferta.precio,
            'moneda': oferta.moneda,
            'proveedor': oferta.tienda.nombre,
            'pais': oferta.tienda.pais.nombre,
            'imagen_url': '',
        })

    resultados = sorted(resultados, key=lambda item: item['precio'])

    context = {
        'resultados': resultados,
        'categorias': categorias,
        'marcas': marcas,
        'modelos': modelos,
        'paises': paises,
        'precio_max': precio_max,
        'q': q,
        'categoria_id': categoria_id,
        'marca': marca,
        'modelo': modelo,
        'pais_id': pais_id,
        'fuente': fuente,
    }
    return render(request, 'usuario/BuscarRepuesto.html', context)


def detalle_repuesto(request, repuesto_id):
    repuesto = Repuesto.objects.select_related('catalogo_repuesto', 'empresa').get(id=repuesto_id)
    return render(request, 'usuario/DetalleRepuesto.html', {'repuesto': repuesto})


def ir_oferta_externa(request, oferta_id):
    oferta = get_object_or_404(
        OfertaExterna.objects.select_related('tienda'),
        id=oferta_id,
        tienda__activa=True,
    )
    forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR', '')
    ip = forwarded_for.split(',')[0].strip() if forwarded_for else request.META.get('REMOTE_ADDR')
    ClickSalida.objects.create(
        oferta_externa=oferta,
        ip=ip if ip else None,
        user_agent=request.META.get('HTTP_USER_AGENT', ''),
        referer=request.META.get('HTTP_REFERER', ''),
    )
    return redirect(oferta.url_producto)
