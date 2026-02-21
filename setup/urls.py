"""
URL configuration for setup project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from api_clientes.api import viewsets

router = routers.DefaultRouter()
router.register(r'Cliente', viewsets.ClienteViewSet, basename='cliente')
router.register(r'Plano', viewsets.PlanoViewSet, basename='plano')
router.register(r'Valor', viewsets.ValorViewSet, basename='valor')
router.register(r'Instalador', viewsets.InstaladorViewSet, basename='instalador')
router.register(r'data_pagamento', viewsets.DataPagViewSet, basename='datapag')
router.register(r'data_vencimento', viewsets.DataVencViewSet, basename='datavenc')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
]
