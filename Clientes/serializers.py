from rest_framework import serializers
from .models import Cliente
import requests

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'

    def create(self, validated_data):
        cep_enviado = validated_data.get('cep')
        url = f"https://viacep.com.br/ws/{cep_enviado}/json/"
        resposta = requests.get(url)
        dados_viacep = resposta.json()

        if 'erro' in dados_viacep:
            raise serializers.ValidationError('O cep está incorreto')

        validated_data['logradouro'] = dados_viacep.get('logradouro')    
        validated_data['bairro'] = dados_viacep.get('bairro')    
        validated_data['cidade'] = dados_viacep.get('localidade')    
        validated_data['uf'] = dados_viacep.get('uf')    

        return super().create(validated_data)        
