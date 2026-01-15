# django
from django.db import models
from applications.cards.models.booklet_user import BookletUser
from applications.cards.models.question import Question

# local
from applications.utils.models import TimeStampModel

class BookletUserAnswer(TimeStampModel):
    
    GREEN = 'GREEN'
    RED = 'RED'
    NA = 'NA'

    TYPE_ANSWER = [
        (GREEN, 'green'),
        (RED, 'red'),
        (NA, 'na')
    ]

    booklet_user = models.ForeignKey(BookletUser, on_delete=models.PROTECT)
    question = models.ForeignKey(Question, on_delete=models.PROTECT)
    type_answer = models.CharField("tipo respuesta", max_length=128, choices=TYPE_ANSWER)
    state = models.BooleanField(default=True)

    class Meta:
        verbose_name = "BookletUserAnswer"
        verbose_name_plural = 'BookletUserAnswers'

    def __str__(self):
        return str(self.pk) + " " + self.type_answer + " " + self.question.name
