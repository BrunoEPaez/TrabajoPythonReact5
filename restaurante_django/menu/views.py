from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Plato, Venta, Ajustes
from .serializers import PlatoSerializer, VentaSerializer

class PlatoViewSet(viewsets.ModelViewSet):
    queryset = Plato.objects.all().order_by('-id')
    serializer_class = PlatoSerializer

class VentaViewSet(viewsets.ModelViewSet):
    queryset = Venta.objects.all().order_by('-fecha')
    serializer_class = VentaSerializer

@api_view(['POST', 'GET'])
def toggle_maintenance(request):
    config, created = Ajustes.objects.get_or_create(id=1)
    if request.method == 'POST':
        val = request.data.get('value')
        if val is not None:
            config.mantenimiento = val
            config.save()
    return Response({'value': config.mantenimiento})

@api_view(['POST'])
def checkout(request):
    try:
        data = request.data
        items = data.get('items', [])
        detalles_entrega = data.get('detalles_entrega', {})
        
        # 1. Generar resumen de productos para la base de datos
        resumen = ""
        for item in items:
            p = Plato.objects.get(id=item['id'])
            resumen += f"{item['quantity']}x {p.nombre}, "
            # Descontar stock
            if p.stock >= item['quantity']:
                p.stock -= item['quantity']
                p.save()

        # 2. Crear el registro de venta
        nueva_venta = Venta.objects.create(
            productos=resumen.strip(", "),
            total=data.get('total'),
            metodo_pago=data.get('metodo'),
            metodo_entrega=data.get('entrega'),
            direccion=detalles_entrega.get('direccion'),
            telefono=detalles_entrega.get('telefono')
        )

        return Response({"status": "ok", "id": nueva_venta.id}, status=201)
    except Exception as e:
        return Response({"error": str(e)}, status=400)