from api_clientes import models
from rest_framework import viewsets
from api_clientes.api import serializers

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = models.Cliente.objects.all()
    serializer_class = serializers.ClienteSerializer
    
class PlanoViewSet(viewsets.ModelViewSet):
    queryset = models.Plano.objects.all()
    serializer_class = serializers.PlanoSerializer

class ValorViewSet(viewsets.ModelViewSet):
    queryset = models.Valor.objects.all()
    serializer_class = serializers.ValorSerializer

class InstaladorViewSet(viewsets.ModelViewSet):
    queryset = models.Instalador.objects.all()
    serializer_class = serializers.InstaladorSerializer

class DataPagViewSet(viewsets.ModelViewSet):
    queryset = models.DataPag.objects.all()
    serializer_class = serializers.DataPagSerializer

class DataVencViewSet(viewsets.ModelViewSet):
    queryset = models.DataVenc.objects.all()
    serializer_class = serializers.DataVencSerializer

