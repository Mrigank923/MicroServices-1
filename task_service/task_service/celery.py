import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "task_service.settings")

app = Celery("task_service", broker="amqp://guest:guest@localhost//")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
