from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Productos , Factura  
from decimal import Decimal
from django.views.decorators.csrf import csrf_exempt

CODIGOS_DESCUENTO = {
    'DESCUENTO10': 0.10,
    'DESCUENTO20': 0.20,
    'SUPER5': 0.05,
}

def home(request):
    productos = Productos.objects.all()
    categorias = Productos.objects.values_list('nombre', flat=True).distinct()  
    return render(request, 'base.html', {
        'productos': productos,
        'categorias': categorias,
    })

def productos(request):
    productos = Productos.objects.all()
    return render(request, 'productos.html', {'productos': productos})

def categorie(request):
    productos = Productos.objects.all()
    return render(request, 'categorie.html', {'productos': productos})


def producto_unico(request, pk):
    producto = get_object_or_404(Productos, pk=pk)
    return render(request, 'producto_unico.html', {'producto': producto})

def agregar_carrito(request, pk):
    producto = get_object_or_404(Productos, pk=pk)
    carrito = request.session.get('carrito', {})
    carrito[str(pk)] = carrito.get(str(pk), 0) + 1
    request.session['carrito'] = carrito
    return redirect('carrito')

def agregar_al_carrito(request, producto_id):
    if request.method == 'POST':
        carrito = request.session.get('carrito', {})
        carrito[str(producto_id)] = carrito.get(str(producto_id), 1)
        request.session['carrito'] = carrito
        return redirect('carrito')  # O redirige donde prefieras

def eliminar_carrito(request, pk):
    carrito = request.session.get('carrito', {})
    carrito.pop(str(pk), None)
    request.session['carrito'] = carrito
    return redirect('carrito')

def carrito(request):
    carrito = request.session.get('carrito', {})
    productos = Productos.objects.filter(pk__in=carrito.keys())
    items = []
    total = Decimal('0')
    descuento = Decimal('0')
    codigo_aplicado = request.session.get('codigo_descuento', '')
    porcentaje = Decimal(str(CODIGOS_DESCUENTO.get(codigo_aplicado, 0)))
    for producto in productos:
        cantidad = carrito[str(producto.pk)]
        subtotal = producto.precio * cantidad
        total += subtotal
        items.append({'producto': producto, 'cantidad': cantidad, 'subtotal': subtotal})
    descuento = total * porcentaje
    total_final = total - descuento
    return render(request, 'carrito.html', {
        'items': items,
        'total': total_final,
        'descuento': descuento,
        'codigo_aplicado': codigo_aplicado
    })

def agregar_carrito_ajax(request):
    if request.method == 'POST':
        pk = request.POST.get('pk')
        cantidad = int(request.POST.get('cantidad', 1))
        carrito = request.session.get('carrito', {})
        carrito[pk] = carrito.get(pk, 0) + cantidad
        request.session['carrito'] = carrito
        return JsonResponse({'ok': True, 'carrito': carrito})
    return JsonResponse({'ok': False})

def actualizar_carrito_ajax(request):
    if request.method == 'POST':
        pk = request.POST.get('pk')
        cantidad = int(request.POST.get('cantidad', 1))
        carrito = request.session.get('carrito', {})
        if cantidad > 0:
            carrito[pk] = cantidad
        else:
            carrito.pop(pk, None)
        request.session['carrito'] = carrito
        return JsonResponse({'ok': True, 'carrito': carrito})
    return JsonResponse({'ok': False})

def aplicar_descuento_ajax(request):
    if request.method == 'POST':
        codigo = request.POST.get('codigo', '').strip().upper()
        if codigo in CODIGOS_DESCUENTO:
            request.session['codigo_descuento'] = codigo
            return JsonResponse({'ok': True, 'porcentaje': CODIGOS_DESCUENTO[codigo]})
        else:
            return JsonResponse({'ok': False, 'error': 'Código no válido'})
    return JsonResponse({'ok': False})

def confirmar_compra(request):
    carrito = request.session.get('carrito', {})
    productos = Productos.objects.filter(pk__in=carrito.keys())
    items = []
    total = Decimal('0')
    codigo_aplicado = request.session.get('codigo_descuento', '')
    porcentaje = Decimal(str(CODIGOS_DESCUENTO.get(codigo_aplicado, 0)))
    for producto in productos:
        cantidad = carrito[str(producto.pk)]
        subtotal = producto.precio * cantidad
        total += subtotal
        items.append({'producto': producto, 'cantidad': cantidad, 'subtotal': subtotal})
    descuento = total * porcentaje
    total_final = total - descuento

    if request.method == 'POST':
        cliente = request.POST.get('cliente')
        direccion = request.POST.get('direccion')
        ciudad = request.POST.get('ciudad')
        telefono = request.POST.get('telefono')
        email = request.POST.get('email')
        productos_txt = str(items)
        factura = Factura.objects.create(
            cliente=cliente,
            direccion=direccion,
            ciudad=ciudad,
            telefono=telefono,
            email=email,
            total=total_final,
            productos=productos_txt
        )
        
        request.session['carrito'] = {}
        request.session['codigo_descuento'] = ''
        return render(request, 'confirmar_compra.html', {
            'items': [],
            'total': 0,
            'factura': factura,
            'compra_confirmada': True
        })

    return render(request, 'confirmar_compra.html', {
        'items': items,
        'total': total_final,
        'descuento': descuento,
        'codigo_aplicado': codigo_aplicado
    })

@csrf_exempt
def agregar_al_carrito_ajax(request):
    if request.method == 'POST':
        producto_id = request.POST.get('producto_id')
        carrito = request.session.get('carrito', {})
        carrito[producto_id] = carrito.get(producto_id, 1)
        request.session['carrito'] = carrito
        return JsonResponse({'ok': True})
    return JsonResponse({'ok': False})

def buscar_productos(request):
    query = request.GET.get('q', '')
    resultados = Productos.objects.filter(nombre__icontains=query)
    mensaje = ""
    if not resultados.exists():
        mensaje = "El producto se ha agotado"
    return render(request, 'productos.html', {
        'productos': resultados,
        'mensaje': mensaje,
        'query': query,
    })