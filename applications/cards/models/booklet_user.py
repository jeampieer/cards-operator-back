# django
from django.db import models
from applications.cards.models.booklet import Booklet
from applications.users.models import User
from applications.cards.models.location import Location
from django.utils import timezone

from applications.cards.managers.booklet_user import BookletUserManager

# local
from applications.utils.models import TimeStampModel

class BookletUser(TimeStampModel):

    CONFORME = 'CONFORME'
    STAND_BY = 'STAND_BY'

    STATUS = [
        (CONFORME, 'conforme'),
        (STAND_BY, 'stand_by'),
    ]

    booklet = models.ForeignKey(Booklet, on_delete=models.PROTECT)
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name='booklet_user')
    user_supervisor = models.ForeignKey(User, on_delete=models.PROTECT, related_name='booklet_user_supervisor', blank=True, null=True)
    location = models.ForeignKey(Location, on_delete=models.PROTECT, blank=True, null=True)
    date = models.DateField("Fecha", blank=True, null=True, default=timezone.now)
    time = models.TimeField("Hora", blank=True, null=True)
    geo_latitud = models.CharField("Latitud", max_length=250, blank=True, null=True)
    geo_longitud = models.CharField("Longitud", max_length=250, blank=True, null=True)
    geo_altura = models.CharField("Altura", max_length=250, blank=True, null=True)
    geo_date_time = models.DateTimeField("Fecha y hora Geo",  blank=True, null=True)
    status = models.CharField("Estado Cartilla",max_length=128, choices=STATUS, default=CONFORME)
    state = models.BooleanField(default=True)

    objects = BookletUserManager()

    class Meta:
        verbose_name = "BookletUser"
        verbose_name_plural = 'BookletUsers'

    def __str__(self):
        return self.booklet.name + " " + self.user.first_name + " " + str(self.user.area)
    
    def save(self, *args, **kwargs):
        if not self.pk:  # Solo si el objeto es nuevo
            self.date = timezone.localtime(timezone.now()).date()
            self.time = timezone.localtime(timezone.now()).time()
            self.geo_date_time = timezone.now()
        return super().save(*args, **kwargs)
    
