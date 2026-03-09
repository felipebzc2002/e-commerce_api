from django.db import models
from Clientes.models import Cliente
from produtos.models import Produto
# Create your models here.

class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    data_de_criacao = models.DateTimeField(auto_now_add=True)
    status = (
        ('Pendente', 'Pagamento_pendente'),
        ('Realizado', 'pagamento_realizado')
    )
    status_de_pagamento = models.CharField(max_length=20, choices = status, default='Pendente')    
    
    @property
    def total(self):
        soma = 0
        meus_itens = self.itens.all()
        for item in meus_itens:
            soma += item.subtotal
        return soma 

class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='itens') 
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.IntegerField(default=1)
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)    

    @property
    def subtotal(self):
        return self.quantidade * self.preco_unitario