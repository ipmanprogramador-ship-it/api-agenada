from django.shortcuts import render
from rest_framework import generics
from agenda.models import Agenda, Servico, Disponibilidade
from agenda.serializer import (
    AgendaSerializer,
    ServicoSerializer,
    DisponibilidadeSerializer,
)


class AgendaList(generics.ListCreateAPIView):
    """
    Endpoint que permite cria e visualizar
    """

    queryset = Agenda.objects.all()
    serializer_class = AgendaSerializer


class AgendaDetail(generics.RetrieveUpdateDestroyAPIView):
    """
    Endpoint que permite  detalhar deleta e atualizar
    """

    queryset = Agenda.objects.all()
    serializer_class = AgendaSerializer


class DisponivelList(generics.ListAPIView):
    """
    Endpoint que permite visualizar as disponiblidade do prestador
    """

    queryset = Disponibilidade.objects.all()
    serializer_class = DisponibilidadeSerializer


class ServicoList(generics.ListAPIView):
    """
    Endpoint que permite visualizar as servicos
    """

    queryset = Servico.objects.all()
    serializer_class = ServicoSerializer
