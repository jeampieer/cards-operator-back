# django
from django.db import models
from applications.cards.models.question import Question
from applications.users.models import User

# local
from applications.utils.models import TimeStampModel

class Answer(TimeStampModel):
    
    GREEN = 'GREEN'
    RED = 'RED'
    NA = 'NA'

    TYPE = [
        (GREEN, 'green'),
        (RED, 'red'),
        (NA, 'na')
    ]

    question = models.ForeignKey(Question, on_delete=models.PROTECT)
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    type = models.CharField("tipo", max_length=128, choices=TYPE)
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Answer"
        verbose_name_plural = 'Answers'

    def __str__(self):
        return self.type