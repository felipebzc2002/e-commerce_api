from rest_framework import serializers
from .models import Pedido, ItemPedido
from django.db import transaction

class ItemPedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemPedido
        fields = [  'produto',
                    'quantidade',
                    'preco_unitario',
                    'subtotal']
        read_only_fields = ['preco_unitario', 'subtotal']

class PedidoSerializer(serializers.ModelSerializer):
    itens = ItemPedidoSerializer(many=True)
    class Meta:
        model = Pedido
        fields = ['id',
                   'cliente', 
                   'data_de_criacao', 
                   'status_de_pagamento', 
                   'itens',
                   'total']  
        read_only_fields = ['cliente']

    def create(self, validated_data):
        itens_data = validated_data.pop('itens')
        with transaction.atomic():
            pedido = Pedido.objects.create(**validated_data)
        for item in itens_data:
            produto_real = item['produto']
            quantidade_comprada = item['quantidade']
            if produto_real.estoque < quantidade_comprada:
                raise serializers.ValidationError(
                        f"Estoque insuficiente para o produto {produto_real.nome}. Temos apenas {produto_real.estoque} unidades."
                    )
            produto_real.estoque -= quantidade_comprada
            produto_real.save()
            preco_verdadeiro = produto_real.preco
            ItemPedido.objects.create(
                    pedido=pedido, 
                    preco_unitario=preco_verdadeiro, 
                    **item
                )

        return pedido   