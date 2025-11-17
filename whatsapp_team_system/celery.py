import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'whatsapp_team_system.settings')
app = Celery('whatsapp_team_system')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()