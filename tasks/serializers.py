from django.utils import timezone
from rest_framework import serializers
from users.models import User
from users.serializers import MeSerializer
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    owner = MeSerializer(read_only=True)
    assignee = MeSerializer(read_only=True)
    assignee_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), source="assignee", write_only=True
    )

    class Meta:
        model = Task
        fields = "__all__"

    def validate_due_date(self, value):
        if value < timezone.now():
            raise serializers.ValidationError("Due date cannot be in the past.")
        return value

    def validate_assignee(self, value):
        if value is None:
            raise serializers.ValidationError("Assignee cannot be null.")
        return value

    def validate_priority(self, value):
        if value not in dict(Task.PRIORITY_CHOICES).keys():
            raise serializers.ValidationError("Invalid priority choice.")
        return value

    def validate_status(self, value):
        if value not in dict(Task.STATUS_CHOICES).keys():
            raise serializers.ValidationError("Invalid status choice.")
        return value
