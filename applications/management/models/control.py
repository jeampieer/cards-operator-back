# django
from django.db import models

# local
from applications.utils.models import TimeStampModel

class Control(TimeStampModel):  
    name = models.CharField("nombre", max_length=128)    
    latitude = models.DecimalField('latitud', max_digits=18, decimal_places=9, null=True, blank=True)
    longitude = models.DecimalField('longitud', max_digits=18, decimal_places=9, null=True, blank=True)
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Punto de control"
        verbose_name_plural = 'Puntos de control'

    def __str__(self):
        return self.name