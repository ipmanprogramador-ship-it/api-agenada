from django.shortcuts import render
from rest_framework import generics
from log.serializer import ClientSerializer, PrestadorSerializer
from log.models import Client, Prestador

# Create your views here.


class ClientList(generics.ListCreateAPIView):
    """
    Endpoint que permite cria e visualizar os clientes
    """

    queryset = Client.objects.all()
    serializer_class = ClientSerializer


class ClientDetail(generics.RetrieveUpdateDestroyAPIView):
    """
    Endpoint que permite  detalhar deleta e atualizar
    """

    queryset = Client.objects.all()
    serializer_class = ClientSerializer


class PrestadorList(generics.ListAPIView):
    """
    Endpoint que permite visualizar os perfil dos prestadores.
    seus servicos especialidades tecnicas.
    """

    queryset = Prestador.objects.all()
    serializer_class = PrestadorSerializer
