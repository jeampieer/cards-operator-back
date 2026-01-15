# django
from django.db import models
import uuid
# local
from applications.utils.models import TimeStampModel
from applications.users.models import User, Company
from applications.management.models import Control

def evidence_alcohol_path(instance, filename):
    """Genera ruta para el archivo"""
    ext = filename.split('.')[-1]
    user = instance.user.id
    filename = f'{uuid.uuid4()}.{ext}'

    return f'evidence_alcohol/{user}/{filename}'

class AlcoholTest(TimeStampModel):  

    class Result(models.TextChoices):
        POSITIVO = 'POSITIVO', 'Positivo'
        NEGATIVO = 'NEGATIVO', 'Negativo'

    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name="driver")    
    control = models.ForeignKey(Control, on_delete=models.PROTECT, null=True, blank=True)  
    control_alt = models.CharField("Punto de control alternativo", max_length=128, null=True, blank=True)
    datetime = models.DateTimeField("Fecha y hora")
    shift = models.CharField("Turno", max_length=32)
    type = models.CharField("Tipo", max_length=32, null=True, blank=True)
    company = models.ForeignKey(Company, on_delete=models.PROTECT, null=True, blank=True)  
    evidence = models.FileField("evidencia", upload_to=evidence_alcohol_path, null=True, blank=True)
    result = models.CharField("resultado", max_length=32, choices=Result.choices)
    author = models.ForeignKey(User, on_delete=models.PROTECT, related_name="author") 
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Prueba de alcohol"
        verbose_name_plural = 'Pruebas de alcohol'

    def __str__(self):
        return str(self.user.id)