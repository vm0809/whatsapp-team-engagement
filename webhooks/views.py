from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from twilio.twiml.messaging_response import MessagingResponse
from tasks.models import Task

@csrf_exempt
@require_POST
def twilio_webhook(request):
    incoming_msg = request.POST.get('Body', '').strip()
    response = MessagingResponse()
    
    if incoming_msg.startswith('DONE_'):
        task_id = incoming_msg.split('_')[1]
        try:
            task = Task.objects.get(id=task_id)
            task.status = 'completed'
            task.save()
            
            # Send knowledge test link
            test_url = f"https://kermit-diffusive-bok.ngrok-free.dev/tasks/{task_id}/knowledge-test/"
            response.message(f"✅ Task completed! 📚 Take knowledge test: {test_url}")
            
        except:
            response.message("❌ Task not found.")
    
    elif incoming_msg.startswith('SNOOZE_'):
        task_id = incoming_msg.split('_')[1]
        response.message("⏰ Reminder snoozed for 3 hours!")
    
    else:
        response.message("🤖 Use: DONE_1 or SNOOZE_1")
    
    return HttpResponse(str(response))