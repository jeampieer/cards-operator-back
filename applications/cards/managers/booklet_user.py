from django.db.models import CharField, Value as V, F, When, Case, Q, Subquery, OuterRef, BooleanField, ExpressionWrapper, Count, FloatField,IntegerField, Avg
from django.db.models.functions import ExtractMonth, Concat, ExtractIsoYear, ExtractDay, ExtractHour, ExtractMinute, ExtractSecond, Coalesce, TruncDate, TruncWeek
import traceback
from django.db import models

class BookletUserManager(models.Manager):
    def get_booklet_per_area( self, filter, exclude ):
        try:
            booklets_users = self.select_related(
            ).filter(**filter).exclude(**exclude).values(
                'user__area__name'
            ).annotate(total_tarjetas=Count('id'))
            return booklets_users
        
        except Exception as e:
            print(traceback.format_exc())
            return self.none()
        
    def get_booklet_per_danger( self, filter, exclude ):
        try:
            booklets_users_dangers = self.select_related(
            ).filter(**filter).exclude(**exclude).values(
                'booklet__name'
            ).annotate(total_tarjetas=Count('id')).order_by("-total_tarjetas")
            return booklets_users_dangers
        
        except Exception as e:
            print(traceback.format_exc())
            return self.none()
        
    def get_booklet_average( self, filter, exclude ):
        try:
            booklets_users_average = self.select_related(
            ).filter(**filter).exclude(**exclude).annotate(
                fecha=TruncDate('date')
            ).values('fecha').annotate(
                total_tarjetas=Count('id')
            ).aggregate(
                promedio_tarjetas=Avg('total_tarjetas')
            )

            return booklets_users_average.get("promedio_tarjetas")

        except Exception as e:
            print(traceback.format_exc())
            return self.none()
    
    def get_booklet_average_week( self, filter, exclude ):
        try:
            booklets_users_average = self.select_related(
            ).filter(**filter).exclude(**exclude).annotate(
                fecha=TruncWeek('date')
            ).values('fecha').annotate(
                total_tarjetas=Count('id')
            ).aggregate(
                promedio_tarjetas=Avg('total_tarjetas')
            )

            return booklets_users_average.get("promedio_tarjetas")

        except Exception as e:
            print(traceback.format_exc())
            return self.none()
        