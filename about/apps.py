from django.apps import AppConfig


class AboutConfig(AppConfig):
    name = 'about'
    
    def ready(self):
        from . import signals
