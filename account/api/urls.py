from django.urls import path
from . import views


urlpatterns = [
    path('register', views.RegisterAccountAPIView.as_view(), name='register_api'),
    path('profile', views.ProfileAccountAPIView.as_view(), name='profile_api'),
    path('update-profile', views.ProfileUpdateAccountAPIView.as_view(), name='update_profile_api'),
    path('change-password', views.ChangePasswordAccountAPIView.as_view(), name='change_password_api'),
]