from django.urls import path
from . import views

urlpatterns = [
    path('', views.twilio_webhook, name='twilio-webhook'),
]