from django.db import models
from users.models import User


class Task(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("in_progress", "In Progress"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]
    PRIORITY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    priority = models.CharField(
        max_length=10, choices=PRIORITY_CHOICES, default="medium"
    )
    owner = models.ForeignKey(
        User, related_name="created_tasks", on_delete=models.CASCADE
    )
    assignee = models.ForeignKey(
        User, related_name="assigned_tasks", on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField()
