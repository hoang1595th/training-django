import pytest
from rest_framework.test import APIClient
from users.models import User
from tasks.models import Task
from django.utils import timezone
from datetime import timedelta
from django.urls import reverse


@pytest.mark.django_db
def test_stats_view_admin():
    admin = User.objects.create_user(username="admin", password="123", role="admin")
    client = APIClient()

    # Lấy token
    response = client.post("/api/token/", {"username": "admin", "password": "123"})
    token = response.data["access"]
    client.credentials(HTTP_AUTHORIZATION="Bearer " + token)

    # Tạo task
    Task.objects.create(
        title="T1",
        status="pending",
        owner=admin,
        assignee=admin,
        due_date=timezone.now() + timedelta(days=1),
    )
    Task.objects.create(
        title="T2",
        status="completed",
        owner=admin,
        assignee=admin,
        due_date=timezone.now() + timedelta(days=2),
    )

    response = client.get(reverse("task-stats"))
    assert response.status_code == 200
    assert "pending" in response.data
