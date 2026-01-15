# django
from django.db import models
from applications.cards.models.category import Category
from applications.cards.models.sub_category import SubCategory

# local
from applications.utils.models import TimeStampModel

class Question(TimeStampModel):
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    sub_category = models.ForeignKey(SubCategory, on_delete=models.PROTECT, null= True, blank=True)
    name = models.CharField("nombre", max_length=250)
    order = models.IntegerField("order")
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Question"
        verbose_name_plural = 'Questions'

    def __str__(self):
        return f"{self.id} - {self.name}"