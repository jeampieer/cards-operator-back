# django
from django.db import models
from applications.cards.models.booklet import Booklet

# local
from applications.utils.models import TimeStampModel

class Category(TimeStampModel):
    booklet = models.ForeignKey(Booklet, on_delete=models.PROTECT)
    name = models.CharField("nombre", max_length=128)
    order = models.IntegerField("order")  
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = 'Categories'

    def __str__(self):
        return f"{self.id} - {self.name}"