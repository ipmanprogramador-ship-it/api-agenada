from rest_framework import serializers
from agenda.models import Servico, Agenda, Disponibilidade


class ServicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servico
        fields = "__all__"


class DisponibilidadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Disponibilidade
        fields = "__all__"


class AgendaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Agenda
        fields = [
            "cliente",
            "tipo_servico",
            "data",
            "hora",
            "prestador",
            "agenda",
            "criado_em",
        ]
