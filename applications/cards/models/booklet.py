# django
from django.db import models

from applications.cards.models.card import Card

# local
from applications.utils.models import TimeStampModel

class Booklet(TimeStampModel):
    card = models.ForeignKey(Card, on_delete=models.PROTECT)
    name = models.CharField("nombre", max_length=128)    
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Booklet"
        verbose_name_plural = 'Booklets'

    def __str__(self):
        return self.name