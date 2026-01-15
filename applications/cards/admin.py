from django.contrib import admin

from applications.cards.models import Booklet, Category, SubCategory, Question, Answer, Card, BookletUser, BookletUserAnswer
from applications.cards.models.location import Location
from applications.cards.models.alert import Alert
# Register your models here.

admin.site.register(Booklet)
admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Question)
admin.site.register(Answer)
admin.site.register(Card)
admin.site.register(BookletUser)
admin.site.register(BookletUserAnswer)
admin.site.register(Location)
admin.site.register(Alert)