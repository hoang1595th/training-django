from rest_framework import generics, permissions
from .serializers import RegisterSerializer, MeSerializer
from .models import User


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    # Override the perform_create method to set the role based on user type
    def perform_create(self, serializer):
        user = self.request.user
        data = serializer.validated_data.copy()
        if user.is_authenticated and getattr(user, "role", None) == "admin":
            pass
        else:
            data["role"] = "staff"
        serializer.save(**data)


class MeView(generics.RetrieveAPIView):
    serializer_class = MeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
