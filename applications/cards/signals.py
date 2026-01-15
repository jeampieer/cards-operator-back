from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import BookletUserAnswer, BookletUser
        
@receiver(post_save, sender=BookletUserAnswer)
def update_booklet_user_status(sender, instance, **kwargs):
    if instance.type_answer == BookletUserAnswer.RED:
        try:
            booklet_user = instance.booklet_user
            booklet_user.status = BookletUser.STAND_BY
            booklet_user.save()
        except BookletUser.DoesNotExist:
            pass



