from rest_framework.generics import CreateAPIView
from .serializers import RegisterSerializer
from .models import CustomUser
from rest_framework.permissions import AllowAny

class RegisterView(CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]