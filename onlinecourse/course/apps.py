# platform/apps.py
import os
from django.apps import AppConfig
from django.conf import settings

class PlatformConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "course"

    def ready(self):
        from . import signals  # noqa

        folders = [
            os.path.join(settings.MEDIA_ROOT, "students"),
            os.path.join(settings.MEDIA_ROOT, "instructors"),
            os.path.join(settings.MEDIA_ROOT, "student_submissions"),
        ]
        for f in folders:
            os.makedirs(f, exist_ok=True)
