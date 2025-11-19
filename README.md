# WhatsApp Team Engagement System

A Django-based platform for managing team tasks and sending automated reminders via WhatsApp and voice calls. The system integrates with Twilio, Meta Graph API, and ElevenLabs to provide comprehensive task management and team engagement.

## ✨ Features

- **Task Management**: Create, assign, and track tasks with status updates
- **WhatsApp Reminders**: Send automated task reminders via WhatsApp using Twilio
- **Voice Reminders**: Generate and send voice reminders using ElevenLabs AI
- **Knowledge Testing**: Create and administer knowledge tests after task completion
- **Team Member Management**: Add, remove, and manage team members
- **Meta Verification**: User verification using Meta Graph API
- **Scheduled Reminders**: Automated reminder scheduling using Celery
- **REST API**: Full REST API for task and reminder management
- **Multi-Database Support**: SQLite for development, PostgreSQL for production
- **CORS Support**: Built-in CORS configuration for cross-origin requests

## 🛠 Tech Stack

### Backend
- **Django 4.2.7** - Web framework
- **Django REST Framework 3.14.0** - REST API
- **Celery 5.3.4** - Asynchronous task queue
- **Redis 5.0.1** - Message broker

### Integrations
- **Twilio 8.10.0** - WhatsApp messaging
- **ElevenLabs 0.2.26** - AI voice generation
- **Meta Graph API** - User verification

### Database
- **SQLite** - Development (default)
- **PostgreSQL** - Production
- **psycopg2-binary** - PostgreSQL adapter

### Deployment
- **Gunicorn 21.2.0** - WSGI HTTP Server
- **WhiteNoise 6.6.0** - Static file serving
- **Railway** - Cloud deployment platform

## 📁 Project Structure

```
whatsapp-team-engagement/
├── whatsapp_team_system/      # Main project configuration
│   ├── settings.py            # Django settings
│   ├── urls.py                # URL routing
│   ├── celery.py              # Celery configuration
│   ├── wsgi.py                # WSGI application
│   └── Procfile               # Railway deployment config
├── tasks/                     # Task management app
│   ├── models.py              # Task, UserProfile, KnowledgeTest models
│   ├── views.py               # Task views
│   ├── urls.py                # Task URL patterns
│   ├── admin.py               # Django admin configuration
│   ├── migrations/            # Database migrations
│   └── templates/tasks/       # Task templates
├── reminders/                 # Reminder management app
│   ├── services.py            # Twilio, ElevenLabs, Meta services
│   ├── tasks.py               # Celery tasks
│   ├── schedules.py           # Reminder scheduling logic
│   └── __init__.py
├── webhooks/                  # WhatsApp webhook handlers
│   ├── views.py               # Webhook endpoints
│   ├── urls.py                # Webhook URL patterns
│   └── __init__.py
├── media/                     # User-generated media
│   └── voice_reminders/       # Generated voice reminder files
├── templates/                 # HTML templates
├── requirements.txt           # Python dependencies
├── manage.py                  # Django CLI
├── db.sqlite3                 # SQLite database (dev)
├── runtime.txt                # Python version
└── railway.json               # Railway deployment config
```

## 📦 Prerequisites

- Python 3.8+
- pip (Python package manager)
- PostgreSQL (for production) or SQLite (for development)
- Redis (for Celery)
- Twilio Account 
- ElevenLabs API Key
- Meta App credentials (for verification)

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/vm0809/whatsapp-team-engagement.git
cd whatsapp-team-engagement
```

### 2. Create and Activate Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Create Environment File

Create a `.env` file in the root directory with the following variables:

```env
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (for production)
DATABASE_URL=postgresql://user:password@host:port/dbname

# Twilio Configuration
TWILIO_ACCOUNT_SID=your-twilio-account-sid
TWILIO_AUTH_TOKEN=your-twilio-auth-token
TWILIO_WHATSAPP_NUMBER=+1234567890

# ElevenLabs Configuration
ELEVENLABS_API_KEY=your-elevenlabs-api-key

# Meta Graph API Configuration
META_APP_ID=your-meta-app-id
META_ACCESS_TOKEN=your-meta-access-token

# Celery Configuration
CELERY_BROKER_URL=redis://localhost:6379/0
```

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `SECRET_KEY` | Django secret key | Yes |
| `DEBUG` | Debug mode (True/False) | No (default: False) |
| `DATABASE_URL` | PostgreSQL connection string | No (uses SQLite if not set) |
| `TWILIO_ACCOUNT_SID` | Twilio account SID | Yes |
| `TWILIO_AUTH_TOKEN` | Twilio authentication token | Yes |
| `TWILIO_WHATSAPP_NUMBER` | Twilio WhatsApp sender number | Yes |
| `ELEVENLABS_API_KEY` | ElevenLabs API key | Yes |
| `META_APP_ID` | Meta app ID | Yes |
| `META_ACCESS_TOKEN` | Meta access token | Yes |
| `CELERY_BROKER_URL` | Redis connection URL | No (default: SQLite) |

### Database Configuration

**Development**: SQLite (default)
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

**Production**: PostgreSQL (via `DATABASE_URL`)
```python
DATABASES = {
    'default': dj_database_url.config(default=os.environ.get('DATABASE_URL'))
}
```

## 💻 Usage

### Running the Development Server

```bash
# Start Django development server
python manage.py runserver

# Terminal 2 - Django-Q (Automatic reminders)
python manage.py qcluster

# Terminal 3 - Ngrok (Webhook)
ngrok http 8000

#optional In another terminal, start Celery worker
celery -A whatsapp_team_system worker -l info

# Optional: Start Celery beat scheduler
celery -A whatsapp_team_system beat -l info
```

### Admin Panel

Access the Django admin panel at `http://localhost:8000/admin/` with your superuser credentials.

### Creating Tasks

1. Log in to the admin panel
2. Navigate to Tasks > Add Task
3. Fill in task details:
   - Title
   - Description
   - Assigned User
   - Status
   - Due Date

### Sending Reminders

Use the WhatsApp service to send reminders:

```python
from reminders.services import WhatsAppService

service = WhatsAppService()

# Send to specific team member
service.send_task_reminder(task, 'whatsapp:+1234567890')

# Send to all team members
service.send_task_reminder(task)

# Send knowledge test
service.send_knowledge_test(task)
```

## 🔌 API Endpoints

### Task Endpoints

- `GET /api/tasks/` - List all tasks
- `POST /api/tasks/` - Create a new task
- `GET /api/tasks/{id}/` - Get task details
- `PUT /api/tasks/{id}/` - Update task
- `DELETE /api/tasks/{id}/` - Delete task

### Task Views

- `GET /tasks/{id}/` - View task details (HTML)
- `GET /tasks/{id}/knowledge-test/` - Take knowledge test

### Webhook Endpoints

- `POST /webhooks/whatsapp/` - Receive WhatsApp messages

## 📊 Database Models

### UserProfile
Extends Django User model with:
- `phone_number`: User's phone number
- `meta_user_id`: Meta platform user ID
- `meta_verified`: Verification status

### Task
- `title`: Task title
- `description`: Task description
- `assigned_user`: Assigned user (FK)
- `status`: Pending, In Progress, Completed
- `due_date`: Task deadline
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

### TaskReminder
- `task`: Related task (FK)
- `reminder_sent_at`: Timestamp when reminder was sent
- `reminder_type`: WhatsApp or Voice
- `status`: Sent or Failed

### KnowledgeTest
- `task`: Related task (OneToOne)
- `question`: Test question
- `correct_answer`: Expected answer
- `user_answer`: User's submitted answer
- `is_correct`: Answer validation
- `completed_at`: Completion timestamp

## 🚢 Deployment

### Deploy to Railway

1. Connect your GitHub repository to Railway
2. Add environment variables in Railway dashboard
3. Set up PostgreSQL database in Railway
4. Add Redis service for Celery
5. Deploy using the provided `railway.json` configuration

### Procfile Configuration

```procfile
web: gunicorn whatsapp_team_system.wsgi --log-file -
worker: celery -A whatsapp_team_system worker
beat: celery -A whatsapp_team_system beat
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request


## Contact

email: vanshm109@gmail.com
