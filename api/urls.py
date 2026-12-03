from django.urls import path
from api.views import TestEndpointView, ProductView, SingleProductView
urlpatterns = [
    # path('home', TestEndpointView.as_view()),
    path('', ProductView.as_view()),
    path('<str:id>', SingleProductView.as_view())
]