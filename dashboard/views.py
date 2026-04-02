gitfrom django.shortcuts import render
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth
from clientes.models import Cliente
from productos.models import Producto
from ventas.models import Venta
import json

def dashboard_view(request):
    # Total de ventas
    total_ventas = Venta.objects.aggregate(total=Sum('total'))['total'] or 0

    # Total de clientes
    total_clientes = Cliente.objects.count()

    # Productos más vendidos
    productos_mas_vendidos = Producto.objects.annotate(
        total_vendido=Sum('venta__cantidad')
    ).order_by('-total_vendido')[:5]

    # Ingresos por mes
    ingresos_por_mes = Venta.objects.annotate(
        mes=TruncMonth('fecha_venta')
    ).values('mes').annotate(
        total=Sum('total')
    ).order_by('mes')

    # Datos para gráficos
    meses = [item['mes'].strftime('%Y-%m') for item in ingresos_por_mes]
    ingresos = [float(item['total']) for item in ingresos_por_mes]

    productos_nombres = [p.nombre for p in productos_mas_vendidos]
    productos_cantidades = [p.total_vendido or 0 for p in productos_mas_vendidos]

    context = {
        'total_ventas': total_ventas,
        'total_clientes': total_clientes,
        'productos_mas_vendidos': productos_mas_vendidos,
        'meses_json': json.dumps(meses),
        'ingresos_json': json.dumps(ingresos),
        'productos_nombres_json': json.dumps(productos_nombres),
        'productos_cantidades_json': json.dumps(productos_cantidades),
    }
    return render(request, 'dashboard/dashboard.html', context)
