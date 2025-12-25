from django.urls import path, include
from log.views import PrestadorList, ClientDetail, ClientList


urlpatterns = [
    path("login/", ClientList.as_view()),
    path("cliente/update/<int:pk>/", ClientDetail.as_view()),
    path("cliente/delete/<int:pk>/", ClientDetail.as_view()),
    path("cliente/<int:pk>/", ClientDetail.as_view()),
    path("prestadores/", PrestadorList.as_view()),
]
