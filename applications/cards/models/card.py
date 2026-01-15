# django
from django.db import models

# local
from applications.utils.models import TimeStampModel

class Card(TimeStampModel):
    
    icon = models.ImageField(upload_to='cards', blank=True, null=True)
    name = models.CharField("nombre", max_length=128)
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Card"
        verbose_name_plural = 'Cards'

    def __str__(self):
        return self.name