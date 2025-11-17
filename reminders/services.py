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
            # GraphQL-style query
            query = """
            {
                id
                name
                email
            }
            """
            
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
    
    def send_task_reminder(self, task):
        try:
            # For testing - replace with your actual phone number
            test_phone = "whatsapp:+917738274947"  # ⚠️ CHANGE THIS TO YOUR PHONE
            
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
                to=test_phone
            )
            print(f"✅ REAL WhatsApp sent! Message SID: {message.sid}")
            return True
        except Exception as e:
            print(f"❌ WhatsApp failed: {e}")
            return False
    
    def send_knowledge_test(self, task):
        try:
            print(f"🧠 Knowledge Test for: {task.title}")
            return True
        except Exception as e:
            print(f"Knowledge test error: {e}")
            return False