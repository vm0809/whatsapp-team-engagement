from django_q.tasks import async_task

def send_scheduled_reminders():   #The Scheduler will call this function every 3 hours
    """Send reminders every 3 hours for pending tasks"""
    from django.utils import timezone
    from tasks.models import Task, TaskReminder
    from .services import WhatsAppService, VoiceCallService
    
    three_hours_ago = timezone.now() - timezone.timedelta(hours=3)   #Calculate Time Window 
    
    # Get pending tasks that haven't been reminded in last 3 hours
    pending_tasks = Task.objects.filter(
        status__in=['pending', 'in_progress']
    ).exclude(
        taskreminder__reminder_sent_at__gte=three_hours_ago
    )
    
    for task in pending_tasks:
        async_task('reminders.tasks.send_task_reminder', task.id) #end each task to background workers for processing
    
    print(f"✅ Scheduled reminders queued for {pending_tasks.count()} tasks")
    return f"Scheduled {pending_tasks.count()} tasks"

def send_task_reminder(task_id):
    """Send reminder for specific task"""
    from tasks.models import Task, TaskReminder
    from .services import WhatsAppService, VoiceCallService
    
    try:
        task = Task.objects.get(id=task_id)
        if task.status == 'completed':
            return "Task already completed"
        
        # Send WhatsApp
        whatsapp_service = WhatsAppService()
        if whatsapp_service.send_task_reminder(task):
            TaskReminder.objects.create(
                task=task,
                reminder_type='whatsapp',
                status='sent'
            )
        
        # Send Voice
        voice_service = VoiceCallService()
        if voice_service.generate_voice_message(task):
            TaskReminder.objects.create(
                task=task,
                reminder_type='voice',
                status='sent'
            )
            
        return f"Reminder sent for task: {task.title}"
            
    except Exception as e:
        return f"Reminder failed: {e}"