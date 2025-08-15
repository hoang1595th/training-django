from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "priority", "owner", "assignee", "due_date", "created_at")
    list_filter = ("status", "priority", "due_date")
    search_fields = ("title", "description", "owner__email", "assignee__email")
    ordering = ("-created_at",)
