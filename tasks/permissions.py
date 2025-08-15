from rest_framework import permissions
from rest_framework.permissions import IsAuthenticated


class IsOwnerOrAdminManager(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.role in ["admin", "manager"]:
            return True
        return obj.owner == request.user


class IsAdminOrManager(IsAuthenticated):
    def has_permission(self, request, view):
        return super().has_permission(request, view) and request.user.role in [
            "admin",
            "manager",
        ]
