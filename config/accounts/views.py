from django.contrib.auth.models import User
from rest_framework import generics
from .serializers import RegisterSerializer
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from rest_framework.permissions import IsAuthenticated


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer



class LoginView(APIView):

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)

        if not user:
            return Response(
                {"error", "Invalid credentials"}, status=400
            )
        
        token, created = (Token.objects.get_or_create(user=user))

        return Response({
            "token": token.key
        }
        )
    

class ProfileView(APIView):
    permission_classes = [
        IsAuthenticated
    ]


    def get(self, request):
        return Response(
            {"username": request.user.username, "email": request.user.email}
        )

