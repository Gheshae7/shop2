from django.urls import path
from .views import HomePageView #, custom_400_view

app_name = 'home'


urlpatterns = [
    path('', HomePageView.as_view(), name='home_page'),
    # path('400', custom_400_view)
]
