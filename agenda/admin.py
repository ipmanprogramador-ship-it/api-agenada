from django.contrib import admin
from agenda.models import Agenda, Disponibilidade ,Servico
# Register your models here.

admin.site.register(Servico)
admin.site.register(Agenda)
admin.site.register(Disponibilidade)
