from django.db import models
from django.db.models.fields import validators
from log.validate import  validate_telefone,validate_email

# Create your models here.


class Client(models.Model):
    nome = models.CharField(max_length=50)
    email = models.EmailField(validators=[validate_email])
    telefone = models.CharField(max_length=20, validators=[validate_telefone])
    endereco = models.TextField()
    data_do_login = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome}"


class Veiculo(models.Model):
    cliente = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="veiculos")
    placa = models.CharField(max_length=10)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.cliente.nome}"


class Prestador(models.Model):
    user = models.OneToOneField("auth.user", on_delete=models.CASCADE)
    telefone = models.CharField(max_length=20, validators=[validate_telefone])
    especialidade = models.CharField(max_length=30)
    prestador = models.CharField(
        max_length=20,
        choices=[("Actvo", "Activo"), ("Inactivo", "Inactivo")],
        default="Activo",
    )

    def __str__(self):
        return f"{self.user.username}"
