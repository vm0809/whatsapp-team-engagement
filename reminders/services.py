#all api integration services related code
from twilio.rest import Client
from django.conf import settings
from elevenlabs import generate, save, set_api_key

import requests
import json

class MetaGraphService:
    def __init__(self):
        self.access_token = settings.META_ACCESS_TOKEN
        self.base_url = "https://graph.facebook.com/v17.0"
    
    def verify_user(self, user_id):
        """Verify user using Meta Graph API"""
        try:
            url = f"{self.base_url}/{user_id}"
            params = {
                'access_token': self.access_token,
                'fields': 'id,name,email'
            }
            
            response = requests.get(url, params=params)
            
            if response.status_code == 200:
                user_data = response.json()
                print(f"✅ User verified: {user_data.get('name')}")
                return user_data
            else:
                print(f"❌ User verification failed: {response.text}")
                return None
                
        except Exception as e:
            print(f"❌ Meta API error: {e}")
            return None
    
    def get_user_profile(self, user_id):
        """Get user profile data using GraphQL-style query"""
        try:
            url = f"{self.base_url}/{user_id}"
            params = {
                'access_token': self.access_token,
                'fields': 'id,name,email'
            }
            
            response = requests.get(url, params=params)
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Graph API Error: {response.text}")
                return None
                
        except Exception as e:
            print(f"Meta GraphQL error: {e}")
            return None

class VoiceCallService: 
    def __init__(self):
        set_api_key(settings.ELEVENLABS_API_KEY)
    
    def generate_voice_message(self, task):
        try:
            message = f"Hello, this is a reminder about your task: {task.title}. {task.description}. Please check your WhatsApp for more details."
            
            audio = generate(
                text=message,
                voice="EXAVITQu4vr4xnSDxMaL",
                model="eleven_turbo_v2"
            )
            
            # Save audio file
            filename = f"voice_reminder_{task.id}.mp3"
            filepath = f"media/voice_reminders/{filename}"
            import os
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            save(audio, filepath)
            
            print(f"✅ Voice message generated: {filepath}")
            return True
        except Exception as e:
            print(f"❌ Voice generation error: {e}")
            return False

class WhatsAppService:
    def __init__(self):
        self.client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
        self.whatsapp_number = settings.TWILIO_WHATSAPP_NUMBER
        
        # List of numbers to receive messages
        self.team_numbers = [
            'whatsapp:+917738274947',  # Your numbe
            'whatsapp:+919892712762'   # Another team member
        ]
    
    def send_task_reminder(self, task, specific_number=None):
        """Send task reminder to one or all numbers"""
        try:
            numbers_to_message = []
            
            if specific_number:
                # Send to specific number only
                numbers_to_message = [specific_number]
            else:
                # Send to all team numbers
                numbers_to_message = self.team_numbers
            
            results = []
            for number in numbers_to_message:
                message = self.client.messages.create(
                    body=f"""
🔔 Task Reminder: {task.title}

📝 {task.description}

Due: {task.due_date}

Reply:
DONE_{task.id} - Mark as done
SNOOZE_{task.id} - Snooze reminder
                    """,
                    from_=self.whatsapp_number,
                    to=number
                )
                results.append(f"✅ Sent to {number}: {message.sid}")
                print(f"✅ WhatsApp sent to {number}")
            
            return results
        except Exception as e:
            print(f"❌ WhatsApp failed: {e}")
            return False
    
    def send_to_all_team(self, message_text):
        """Send custom message to all team numbers"""
        try:
            results = []
            for number in self.team_numbers:
                message = self.client.messages.create(
                    body=message_text,
                    from_=self.whatsapp_number,
                    to=number
                )
                results.append(f"✅ Sent to {number}: {message.sid}")
                print(f"📢 Broadcast sent to {number}")
            
            return results
        except Exception as e:
            print(f"❌ Broadcast failed: {e}")
            return False
    
    def send_knowledge_test(self, task, specific_number=None):
        """Send knowledge test to one or all numbers"""
        try:
            numbers_to_message = self.team_numbers if not specific_number else [specific_number]
            
            for number in numbers_to_message:
                test_url = f"https://kermit-diffusive-bok.ngrok-free.dev/tasks/{task.id}/knowledge-test/"
                message = self.client.messages.create(
                    body=f"📚 Knowledge Test for: {task.title}\n\nTake your test here: {test_url}",
                    from_=self.whatsapp_number,
                    to=number
                )
                print(f"🧠 Knowledge test sent to {number}")
            
            return True
        except Exception as e:
            print(f"Knowledge test error: {e}")
            return False
    
    def add_team_member(self, phone_number):
        """Add a new team member to receive messages"""
        formatted_number = f'whatsapp:{phone_number}' if not phone_number.startswith('whatsapp:') else phone_number
        
        if formatted_number not in self.team_numbers:
            self.team_numbers.append(formatted_number)
            print(f"✅ Added team member: {formatted_number}")
            return True
        else:
            print(f"ℹ️ Team member already exists: {formatted_number}")
            return False
    
    def remove_team_member(self, phone_number):
        """Remove a team member from receiving messages"""
        formatted_number = f'whatsapp:{phone_number}' if not phone_number.startswith('whatsapp:') else phone_number
        
        if formatted_number in self.team_numbers:
            self.team_numbers.remove(formatted_number)
            print(f"✅ Removed team member: {formatted_number}")
            return True
        else:
            print(f"ℹ️ Team member not found: {formatted_number}")
            return False
    
    def get_team_members(self):
        """Get list of all team members"""
        return self.team_numbers