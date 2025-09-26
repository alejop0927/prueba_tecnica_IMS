from django.apps import AppConfig

class MiAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'mi_app'

    def ready(self):
        from .initial_data import crear_usuarios_precargados
        crear_usuarios_precargados()
