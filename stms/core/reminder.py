 # core/reminder.py (example path)

from apscheduler.schedulers.background import BackgroundScheduler
from django.utils import timezone
from django.core.mail import send_mail
from .models import Task

def send_reminder_emails():
    now = timezone.now()
    tasks = Task.objects.filter(reminder_time__lte=now)

    for task in tasks:
        send_mail(
            subject='Task Reminder: ' + task.title,
            message=f'Reminder: {task.description}',
            from_email='your_email@gmail.com',
            recipient_list=[task.user.email],
        )
        # Optional: task.delete() or mark as reminded

def start():
    scheduler = BackgroundScheduler()
    scheduler.add_job(send_reminder_emails, 'interval', minutes=1)
    scheduler.start()
