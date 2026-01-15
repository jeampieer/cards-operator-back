from django.db import models

from django.db.models import Q

class ApplicationsManager(models.Manager):
    def active(self):
        return self.filter(
            state = True
        ).order_by(
            'id'
        )
    
    def desactive(self):
        return self.filter(
            state = False
        ).order_by(
            'id'
        )