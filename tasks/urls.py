from django.urls import path
from . import views

urlpatterns = [
    path('<int:task_id>/', views.task_detail, name='task-detail'),
    path('<int:task_id>/knowledge-test/', views.knowledge_test, name='knowledge-test'),
]