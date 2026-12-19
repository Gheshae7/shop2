from django.urls import path
from . import views



urlpatterns = [
    path('blog-categories', views.BlogsCategoriesListAPIView.as_view(), name='blogs_list_api'),
    path('add-blog-categories', views.AddsBlogsCategoriesAPIView.as_view(), name='add_blogs_api'),
    path('update-blog-categories', views.UpdatesBlogsCategoriesAPIView.as_view(), name='update_blogs_api'),
    path('delete-blog-category/<pk>', views.DeleteBlogCategoryAPIView.as_view(), name='delete_blog_api'),
]