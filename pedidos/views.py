from django.shortcuts import render
from .serializers import PedidoSerializer
from .models import Pedido
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from Clientes.models import Cliente

# Create your views here.

class PedidoViewSet(viewsets.ModelViewSet):
    serializer_class = PedidoSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self): 
        usuario_logado = self.request.user
        if usuario_logado.is_staff:    
            queryset = Pedido.objects.all()
        else:
            queryset = Pedido.objects.filter(cliente__usuario=usuario_logado)   
        status_filtrado = self.request.query_params.get('status', None)
        if status_filtrado is not None:
            queryset = queryset.filter(status_de_pagamento=status_filtrado)
        return queryset
          
    def perform_create(self, serializer):
        print("---> O DRF PASSOU POR AQUI!") 
        cliente_do_usuario = self.request.user.cliente
        print("---> O CLIENTE ENCONTRADO FOI:", cliente_do_usuario)
        serializer.save(cliente=cliente_do_usuario)