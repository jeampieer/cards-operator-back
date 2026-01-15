# django
from django.db import models
from applications.cards.models.card import Card
from applications.users.models import User

# local
from applications.utils.models import TimeStampModel

class Alert(TimeStampModel):

    card = models.ForeignKey(Card, on_delete=models.PROTECT, related_name='alert_card', blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name='alert_user')
    geo_latitud = models.CharField("Latitud", max_length=250, blank=True, null=True)
    geo_longitud = models.CharField("Longitud", max_length=250, blank=True, null=True)
    geo_altura = models.CharField("Altura", max_length=250, blank=True, null=True)
    date_time = models.DateTimeField("Fecha y hora", blank=True, null=True)
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Alert"
        verbose_name_plural = 'Alerts'

    def __str__(self):
        return str(self.pk)
    
