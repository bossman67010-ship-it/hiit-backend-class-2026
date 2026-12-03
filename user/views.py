from django.shortcuts import render
from rest_framework import generics, permissions, views
from rest_framework.response import Response
from user.serializers import BujuSerializer
# Create your views here.

class BujuView(generics.GenericAPIView):
    serializer_class = BujuSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        return Response (data={"message":"user is valid"}, status=200)
    def patch(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(data={"message": "User is updated"}, status=201)