from django_q.models import Schedule
from django.utils import timezone

def setup_automatic_reminders():
    """Setup automatic 3-hour reminders"""
    
    # Delete existing schedule if any
    Schedule.objects.filter(name='3-hour-task-reminders').delete()
    
    # Create new schedule
    Schedule.objects.create(
        name='3-hour-task-reminders',
        func='reminders.tasks.send_scheduled_reminders',
        minutes=180,  # Every 3 hours
        repeats=-1,   # Repeat forever
        next_run=timezone.now() + timezone.timedelta(minutes=1)  # Start in 1 minute
    )
    print("✅ Automatic 3-hour reminders scheduled!")