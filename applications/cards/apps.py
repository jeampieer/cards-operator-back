from django.apps import AppConfig


class CardsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'applications.cards'

    def ready(self):
        import applications.cards.signals