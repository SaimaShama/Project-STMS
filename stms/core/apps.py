from django.apps import AppConfig
import threading 

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        from . import reminder
        threading.Thread(target=reminder.start).start()
