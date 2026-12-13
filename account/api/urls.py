from django.urls import path
from . import views


urlpatterns = [
    path('register', views.RegisterAccountAPIView.as_view(), name='register_api'),
    path('profile', views.ProfileAccountAPIView.as_view(), name='profile_api'),
    path('update-profile', views.ProfileUpdateAccountAPIView.as_view(), name='update_profile_api'),
    path('change-password', views.ChangePasswordAccountAPIView.as_view(), name='change_password_api'),
    path('forget-password', views.ForgetPasswordAccountAPIView.as_view(), name='forget_password_api'),
    path('reset-password/<uid>/<token>', views.ResetPasswordAccountAPIView.as_view(), name='reset_password_api'),
]