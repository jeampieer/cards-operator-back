# django
from django.db import models

# local
from applications.utils.models import TimeStampModel

class Location(TimeStampModel):
    name = models.CharField("nombre", max_length=128)    
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Location"
        verbose_name_plural = 'Locations'

    def __str__(self):
        return self.name