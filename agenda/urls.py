from django.urls import path
from agenda.views import AgendaDetail, AgendaList, DisponivelList, ServicoList


urlpatterns = [
    path("agenda/add/", AgendaList.as_view()),
    path("agenda/", AgendaDetail.as_view()),
    path("agenda/update/<int:pk>/", AgendaDetail.as_view()),
    path("agenda/clean/<int:pk>/", AgendaDetail.as_view()),
    path("nosso-servicos/", ServicoList.as_view()),
    path("disponibilidade/", DisponivelList.as_view()),
]
