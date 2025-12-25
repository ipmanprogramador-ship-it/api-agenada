from django.db import models
from log.models import Veiculo, Prestador

# Create your models here.


class Servico(models.Model):
    nome = models.CharField(max_length=200)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    duracao_minutos = models.PositiveIntegerField(help_text="Duração em minutos.")

    class Meta:
        ordering = ["preco"]

    def __str__(self):
        return f"{self.nome}"


class Disponibilidade(models.Model):
    """Disponibilidade semanal do prestador (ex: seg 09:00-17:00)."""

    prestador = models.ForeignKey(
        Prestador, related_name="disponibilidades", on_delete=models.CASCADE
    )
    dia_semana = models.IntegerField(
        choices=[
            (i, d)
            for i, d in enumerate(
                ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]
            )
        ]
    )
    inicio = models.TimeField()
    fim = models.TimeField()

    class Meta:
        unique_together = ("prestador", "dia_semana", "inicio", "fim")
        ordering = ("prestador", "dia_semana", "inicio")

    def __str__(self):
        return f"{self.prestador.user.username} {self.get_dia_semana_display()} {self.inicio}-{self.fim}"


class Agenda(models.Model):
    cliente = models.ForeignKey(
        Veiculo, on_delete=models.CASCADE, related_name="agendamento"
    )
    prestador = models.ForeignKey(
        Prestador,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="agendamento",
    )
    tipos_servico = models.ForeignKey(Servico, on_delete=models.PROTECT)
    data = models.DateField()
    hora = models.TimeField()
    agenda = models.CharField(
        max_length=20,
        choices=[
            ("PENDENTE", "Pendente"),
            ("CONFIRMADO", "Confirmado"),
            ("CONCLUIDO", "Concluído"),
            ("CANCELADO", "Cancelado"),
        ],
        default="PENDENTE",
    )
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["data"]

    def __str__(self):
        return f"{self.cliente.nome} {self.prestador.user.username} {self.tipos_servico.nome}"
