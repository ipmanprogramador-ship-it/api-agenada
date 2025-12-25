import re
from django.core.exceptions import ValidationError


def validate_email(value):
    """
    Esta funcão permite validar o email do usuário
    """
    from log.models import Client 
    
    if Client.objects.filter(email=value).exists():
        raise ValidationError("Este email já está cadastrado.")
    
    return value


def validate_telefone(value):
    """
    Validar telefone do cliente comform as regras:
        1. Telefone do cliente deve ter apenas 9 digitos
        2. Telefone do cliente deve ter apenas número não caracters
        3. Telefone  do cliente , é permitido  apenas número e (), -,+ espaço
    """

    if not re.fullmatch(r"[0-9()\-\s+]+", value):
        raise ValidationError(
            " 400 O número do telefone contém caracter invalido!"
        )

    telefone_limpo = re.sub(r"[()\-\s+]", "", value)

    if len(telefone_limpo) < 9:
        raise ValidationError(
            "O número telefone so deve ter apenas 9 digistos"
        )
    return value
