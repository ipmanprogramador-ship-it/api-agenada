from rest_framework import serializers
from django.contrib.auth.models import User
from log.models import Client, Prestador, Veiculo


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "email"]


class PrestadorSerializer(serializers.ModelSerializer):
    user = UserSerializer(many=True, read_only=True)

    class Meta:
        model = Prestador
        fields = ["id", "user", "especialidade", "telefone"]


class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ["id", "usuario", "email", "telefone", "endereco", "data_do_login"]


class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Veiculo
        fields = "__all__"
