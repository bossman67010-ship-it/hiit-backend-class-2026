from django.shortcuts import render
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from authz.serializers import SignupSerializer, LoginSerializer
from django.contrib import auth
from user.models import User
# Create your views here.

class SignupView(generics.GenericAPIView):
    serializer_class = SignupSerializer
    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data.get("email")
        if User.objects.filter(email=email).exists():
            return Response(data={"message": "Email already taken"}, status=400)
        password = serializer.validated_data.pop("password")
        user = serializer.save()
        user.set_password(password)
        user.save()
        return Response(data=serializer.data, status=201)

# class LoginView(generics.GenericAPIView):
#     serializer_class = LoginSerializer
#     def post(self, request):
#         serializer = self.serializer_class(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         email = serializer.validated_data["email"].lower()
#         password = serializer.validated_data["email"]
#         user_exist = User.objects.filter(email=email).first()
#         if not user_exist:
#             return Response(data={"message": "Invalid credentials"}, status=400)
#         user = auth.authenticate(email=email, password=password)
#         if not user:
#             return Response(data={"message": "Invalid credentials"}, status=400)
        

        

