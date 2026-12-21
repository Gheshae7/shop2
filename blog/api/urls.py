from django.urls import path
from . import views



urlpatterns = [
    # region BlogCategory Model
    path('blog-categories', views.BlogsCategoriesListAPIView.as_view(), name='blogs_categories_list_api'),
    path('detail-blog-category/<url_name>', views.DetailBlogCategoryAPIView.as_view(), name='detail_blog_category_list_api'),
    path('add-blog-categories', views.AddsBlogsCategoriesAPIView.as_view(), name='add_blogs_categories_api'),
    path('update-blog-categories', views.UpdatesBlogsCategoriesAPIView.as_view(), name='update_blogs_categories_api'),
    path('delete-blog-category/<pk>', views.DeleteBlogCategoryAPIView.as_view(), name='delete_blog_category_api'),
    # endregion BlogCategory Model
    
    # region BlogTag Model
    path('blog-tags', views.BlogsTagsListAPIView.as_view(), name='blogs_tags_list_api'),
    path('detail-blog-tag/<pk>', views.DetailBlogTagAPIView.as_view(), name='detail_blog_tag_list_api'),
    path('add-blog-tags', views.AddsBlogsTagsAPIView.as_view(), name='add_blogs_tags_api'),
    path('update-blog-tags', views.UpdatesBlogsTagsAPIView.as_view(), name='update_blogs_tags_api'),
    path('delete-blog-tag/<pk>', views.DeleteBlogTagAPIView.as_view(), name='delete_blog_tag_api'),
    # endregion BlogTag Model

    # region Blog Model
    path('blogs', views.BlogsListAPIView.as_view(), name='blogs_list_api'),
    path('detail-blog/<slug>', views.DetailBlogAPIView.as_view(), name='detail_blog_api'),
    path('add-blog', views.AddBlogsAPIView.as_view(), name='add_blogs_api'),
    path('update-blog/<slug>', views.UpdateBlogsAPIView.as_view(), name='update_blogs_api'),
    path('delete-blog/<slug>', views.DeleteBlogTagAPIView.as_view(), name='delete_blogs_api'),
    # endregion Blog Model

    # region BlogSection Model
    path('blogs-sections', views.BlogsSectionsListAPIView.as_view(), name='blogs_sections_list_api'),
    path('detail-blog-section/<pk>', views.DetailBlogSectionAPIView.as_view(), name='detail_blog_section_api'),
    path('add-blog-section', views.AddBlogSectionAPIView.as_view(), name='add_blog_section_api'),
    path('update-blog-section/<pk>', views.UpdateBlogSectionAPIView.as_view(), name='update_blog_section_api'),
    path('delete-blog-section/<pk>', views.DeleteBlogSectionAPIView.as_view(), name='delete_blog_section_api'),
    # endregion BlogSection Model
    
    # region BlogComment Model
    path('blogs-comments', views.BlogsCommentsListAPIView.as_view(), name='blogs_comments_list_api'),
    path('detail-blog-comment/<pk>', views.DetailBlogsCommentsAPIView.as_view(), name='detail_blog_comment_api'),
    path('add-blog-comment', views.AddBlogCommentAPIView.as_view(), name='add_blog_comment_api'),
    path('update-blog-comment/<pk>', views.UpdateBlogCommentAPIView.as_view(), name='update_blog_comment_api'),
    path('delete-blog-comment/<pk>', views.DeleteBlogCommentAPIView.as_view(), name='delete_blog_comment_api'),
    # endregion BlogComment Model
    
    # region BlogComment Model
    path('blog-comment-reactions', views.BlogCommentReactionsListAPIView.as_view(), name='blog_comment_reactions_list_api'),
    path('detail-blog-comment-reaction/<pk>', views.DetailBlogCommentReactionAPIView.as_view(), name='detail_blog_comment_reaction_api'),
    path('add-blog-comment-reaction', views.AddBlogCommentReactionAPIView.as_view(), name='add_blog_comment_reaction_api'),
    path('delete-blog-comment-reaction/<pk>', views.DeleteBlogCommentReactionAPIView.as_view(), name='delete_blog_comment_api'),
    # endregion BlogComment Model
    
    # region BlogLike Model
    path('blog-likes', views.BloglikesListAPIView.as_view(), name='blog_likes_list_api'),
    path('detail-blog-like/<pk>', views.DetailBlogLikeAPIView.as_view(), name='detail_blog_like_api'),
    path('add-blog-like', views.AddBlogLikeAPIView.as_view(), name='add_blog_like_api'),
    path('delete-blog-like/<pk>', views.DeleteBlogLikeAPIView.as_view(), name='delete_blog_like_api'),
    # endregion BlogLike Model
    
    # # region BlogLike Model
    # path('blog-likes', views.BloglikesListAPIView.as_view(), name='blog_likes_list_api'),
    # path('detail-blog-like/<pk>', views.DetailBlogLikeAPIView.as_view(), name='detail_blog_like_api'),
    # path('add-blog-like', views.AddBlogLikeAPIView.as_view(), name='add_blog_like_api'),
    # path('delete-blog-like/<pk>', views.DeleteBlogLikeAPIView.as_view(), name='delete_blog_like_api'),
    # # endregion BlogLike Model
]