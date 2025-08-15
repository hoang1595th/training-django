from django.urls import path
from .views import StatsView, TaskViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("", TaskViewSet)

urlpatterns = [
    path("stats/", StatsView.as_view(), name="task-stats"),
] + router.urls
