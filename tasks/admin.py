from django.contrib import admin
from .models import Task, TaskReminder, KnowledgeTest

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'assigned_user', 'status', 'due_date']
    list_filter = ['status', 'assigned_user']

@admin.register(TaskReminder)
class TaskReminderAdmin(admin.ModelAdmin):
    list_display = ['task', 'reminder_type', 'status', 'reminder_sent_at']

@admin.register(KnowledgeTest)
class KnowledgeTestAdmin(admin.ModelAdmin):
    list_display = ['task', 'is_correct', 'completed_at']