from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20)
    meta_user_id = models.CharField(max_length=100, blank=True, null=True)  # ← ADD THIS
    meta_verified = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.user.username} - {self.phone_number}"
# Add phone number to User profile
class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20)
    
    def __str__(self):
        return f"{self.user.username} - {self.phone_number}"

class Task(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    assigned_user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    due_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.assigned_user.username}"

class TaskReminder(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE)
    reminder_sent_at = models.DateTimeField(auto_now_add=True)
    reminder_type = models.CharField(max_length=20, choices=[('whatsapp', 'WhatsApp'), ('voice', 'Voice')])
    status = models.CharField(max_length=20, choices=[('sent', 'Sent'), ('failed', 'Failed')])

class KnowledgeTest(models.Model):
    task = models.OneToOneField(Task, on_delete=models.CASCADE)
    question = models.TextField(default="What was the main objective of this task?")
    correct_answer = models.CharField(max_length=200)
    user_answer = models.CharField(max_length=200, blank=True)
    is_correct = models.BooleanField(null=True)
    completed_at = models.DateTimeField(null=True, blank=True)