from django.apps import AppConfig


class InstagramAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'instagram_app'

    def ready(self):
        from instagram_app import signals  # Инициализация сигналов
