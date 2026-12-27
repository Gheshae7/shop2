from django.urls import path
from .views import HomePageView, custom_404_view

app_name = 'home'


urlpatterns = [
    path('', HomePageView.as_view(), name='home_page'),
    path('404', custom_404_view, name='404_page')
]
