from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from datetime import timedelta
from django.db.models import Q
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsAdminOrManager, IsOwnerOrAdminManager
from .background_tasks import send_task_created_email, send_task_status_changed_email


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdminManager]
    queryset = Task.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ["status", "priority"]
    search_fields = ["title"]

    # Override the get_queryset method to filter tasks based on user role
    def get_queryset(self):
        user = self.request.user
        if user.role in ["admin", "manager"]:
            return Task.objects.all()
        return Task.objects.filter(Q(owner=user) | Q(assignee=user)).select_related("assignee")

    def perform_create(self, serializer):
        task = serializer.save(owner=self.request.user)
        send_task_created_email.delay(task.id)

    def perform_update(self, serializer):
        task = serializer.save()
        send_task_status_changed_email.delay(task.id)

    # def get_permissions(self):
    #     if self.action == 'destroy':
    #         return [IsAdminOrManager()]

    #     return super().get_permissions()

    # Override the destroy method to restrict deletion
    def perform_destroy(self, instance):
        user = self.request.user
        if user.role not in ["admin", "manager"]:
            raise PermissionDenied("You do not have permission to delete this task.")
        instance.delete()


class StatsView(APIView):
    permission_classes = [IsAdminOrManager]

    # Get statistics of tasks created in the last 7 days
    def get(self, request):
        now = timezone.now()
        past_7_days = now - timedelta(days=7)
        tasks = Task.objects.filter(created_at__gte=past_7_days)

        data = {}
        for status in dict(Task.STATUS_CHOICES).keys():
            data[status] = tasks.filter(status=status).count()

        return Response(data)
