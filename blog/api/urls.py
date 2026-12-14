from django.urls import path
from . import views



urlpatterns = [
    path('blog-categories', views.BlogsCategoriesListAPIView.as_view(), name='blogs_list_api'),
    path('add-blog-categories', views.AddBlogsCategoriesListAPIView.as_view(), name='add_blogs_api'),
    path('update-blog-categories', views.UpdateBlogsCategoriesListAPIView.as_view(), name='update_blogs__api'),
]