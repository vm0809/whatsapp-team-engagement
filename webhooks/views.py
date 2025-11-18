from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from twilio.twiml.messaging_response import MessagingResponse
from twilio.rest import Client
from django.conf import settings
import json
from tasks.models import Task

# ADD THIS FUNCTION AT THE TOP
def make_voice_reminder(to_phone_number, task_name):
    """Make voice call with your audio file"""
    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
    
    # Remove 'whatsapp:' prefix if present
    clean_number = to_phone_number.replace('whatsapp:', '')
    
    try:
        call = client.calls.create(
            twiml=f'''
            <Response>
                <Play>https://kermit-diffusive-bok.ngrok-free.dev/voice_reminder_1.mp3</Play>
                <Pause length="2"/>
                <Say voice="alice">
                    Reminder for task: {task_name}. Check your WhatsApp for details.
                </Say>
            </Response>
            ''',
            to=clean_number,
            from_='+18666167577'  # Your purchased Twilio number for voice calls
        )
        print(f"✅ Voice call initiated to {clean_number}: {call.sid}")
        return True
    except Exception as e:
        print(f"❌ Voice call failed for {clean_number}: {e}")
        return False

# ADD THIS FUNCTION - Send messages to multiple numbers
def send_to_all_numbers(message_text):
    """Send message to all team numbers"""
    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
    
    # LIST OF NUMBERS TO RECEIVE MESSAGES
    team_numbers = [
        'whatsapp:+917738274947',  # Your number
        'whatsapp:+919892712762',  # Other number
    ]
    
    for number in team_numbers:
        try:
            message = client.messages.create(
                body=message_text,
                from_='whatsapp:+14155238886',
                to=number
            )
            print(f"✅ Message sent to {number}")
        except Exception as e:
            print(f"❌ Failed to send to {number}: {e}")

# ADD THIS FUNCTION - Voice calls to multiple numbers
def make_voice_reminder_to_all(task_name):
    """Make voice call to ALL team numbers"""
    team_numbers = [
        'whatsapp:+917738274947',  # Your number
        'whatsapp:+919892712762',  # Other number
    ]
    
    for number in team_numbers:
        make_voice_reminder(number, task_name)

@csrf_exempt
@require_POST
def twilio_webhook(request):
    incoming_msg = request.POST.get('Body', '').strip()
    from_number = request.POST.get('From', '')
    button_text = request.POST.get('ButtonText', '')
    
    response = MessagingResponse()
    
    # Handle button responses
    if button_text == 'Done' or incoming_msg.startswith('DONE_'):
        task_id = incoming_msg.split('_')[1] if incoming_msg.startswith('DONE_') else "1"
        try:
            task = Task.objects.get(id=task_id)
            task.status = 'completed'
            task.save()
            test_url = f"https://kermit-diffusive-bok.ngrok-free.dev/tasks/{task_id}/knowledge-test/"
            
            # Send to original user
            response.message(f"✅ Task completed! 📚 Take knowledge test: {test_url}")
            
            # BROADCAST to all numbers
            send_to_all_numbers(f"🎉 Task '{task.title}' was completed by team member!")
            
        except Exception as e:
            response.message("❌ Task not found.")
    
    elif button_text == 'Snooze' or incoming_msg.startswith('SNOOZE_'):
        task_id = incoming_msg.split('_')[1] if incoming_msg.startswith('SNOOZE_') else "1"
        response.message("⏰ Reminder snoozed for 3 hours! 📞 You'll get a voice call reminder.")
        
        # VOICE CALL TO ALL NUMBERS (CHANGED THIS)
        make_voice_reminder_to_all("First Test Task")
        
        # BROADCAST to all numbers
        send_to_all_numbers(f"⏰ Task reminder was snoozed by team member")
    
    else:
        # Send template with buttons instead of text message
        try:
            client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
            message = client.messages.create(
                from_='whatsapp:+14155238886',  # WhatsApp number for messages
                to=from_number,
                content_sid='HXc78c5f635420222560c6b1c10bf491bb',  # Your template SID
                content_variables=json.dumps({
                    "1": "First Test Task",
                    "2": "Testing the WhatsApp system"
                })
            )
            
            # BROADCAST initial reminder to all numbers
            send_to_all_numbers("🔔 New task reminder sent to the team! Check your WhatsApp.")
            
        except Exception as e:
            # Fallback to text buttons if template fails
            response.message("""Task Reminder: First Test Task

Testing the WhatsApp system

🎯 Quick Actions:

✅ DONE_1 - Mark as done
⏰ SNOOZE_1 - Snooze reminder + Voice call

💡 Just tap one above to copy & send!""")
    
    return HttpResponse(str(response))