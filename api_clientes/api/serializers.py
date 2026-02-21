from api_clientes import models
from rest_framework import serializers

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Cliente
        fields = '__all__'

class PlanoSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Plano
        fields = '__all__'

class ValorSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Valor
        fields = '__all__'

class InstaladorSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Instalador
        fields = '__all__'

class DataPagSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.DataPag
        fields = '__all__'

class DataVencSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.DataVenc
        fields = '__all__'

