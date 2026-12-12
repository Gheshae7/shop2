from django.urls import path
from . import views


urlpatterns = [
    path('register', views.RegisterAccountAPIView.as_view(), name='register_api'),
]