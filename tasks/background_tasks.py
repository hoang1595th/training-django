from celery import shared_task
from django.core.mail import send_mail
from datetime import timedelta
from django.utils import timezone
from .models import Task
from django.conf import settings
import logging

logger = logging.getLogger(__name__)


@shared_task
def send_task_created_email(task_id):
    task = Task.objects.get(id=task_id)

    subject = "New Task Assigned"
    message = f'Task "{task.title}" has been assigned to you.'
    recipient_list = [task.assignee.email]
    from_email = settings.DEFAULT_FROM_EMAIL

    try:
        send_mail(subject, message, from_email, recipient_list)
        logger.info(f"[Email Sent] -> {recipient_list} for task: {task.title}")
    except Exception as e:
        logger.error(f"[Email FAILED] {e}")


@shared_task
def send_task_status_changed_email(task_id):
    task = Task.objects.get(id=task_id)

    subject = "Task Status Updated"
    message = f'Task "{task.title}" status changed to {task.status}.'
    recipient_list = [task.assignee.email]
    from_email = settings.DEFAULT_FROM_EMAIL

    try:
        send_mail(subject, message, from_email, recipient_list)
        logger.info(f"[Status Email Sent] -> {recipient_list}")
    except Exception as e:
        logger.error(f"[Status Email FAILED] {e}")


@shared_task
def remind_due_tasks():
    now = timezone.now()
    soon = now + timedelta(days=1)
    tasks = Task.objects.filter(due_date__range=(now, soon))

    for task in tasks:
        subject = "Task Due Reminder"
        message = f'Reminder: Task "{task.title}" is due soon!'
        recipient_list = [task.assignee.email]
        from_email = settings.DEFAULT_FROM_EMAIL

        try:
            send_mail(subject, message, from_email, recipient_list)
            logger.info(f"[Reminder Sent] -> {recipient_list}")
        except Exception as e:
            logger.error(f"[Reminder FAILED] {e}")
