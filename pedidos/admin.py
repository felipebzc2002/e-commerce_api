from django.contrib import admin
from django.contrib import admin
from .models import Pedido
from .models import Produto
from .models import Cliente


# Registrando o model no painel administrativo
admin.site.register(Produto)
admin.site.register(Cliente)
admin.site.register(Pedido)

