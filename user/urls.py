from django.urls import path
from user.views import BujuView
urlpatterns = [
    path("check", BujuView.as_view())
]