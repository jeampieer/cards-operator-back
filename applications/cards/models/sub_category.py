# django
from django.db import models
from applications.cards.models.category import Category

# local
from applications.utils.models import TimeStampModel

class SubCategory(TimeStampModel):
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    name = models.CharField("nombre", max_length=128)
    order = models.IntegerField("order")   
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "SubCategory"
        verbose_name_plural = 'SubCategories'

    def __str__(self):
        return self.name