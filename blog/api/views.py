from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from rest_framework.authentication import TokenAuthentication
from .serializers import BlogsCategoriesSerializer, UpdateBlogsCategoriesSerializer, BlogsTagsSerializer, UpdateBlogsTagsSerializer, BlogsListSerializer, BlogSectionsListSerializer, BlogCommentsLisrSerializer, BlogDetailSerializer, BlogCommentReactionsListSerializer, BlogLikesListSerializer, BlogViewsListSerializer
from blog.models import BlogCategory, BlogTag, Blog, BlogSection, BlogComment, BlogCommentReaction, BlogLike, BlogView
from rest_framework import status 
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser
from .permissions import IsAuthor, IsUser


# region BlogCategory Model
class BlogsCategoriesListAPIView(APIView):
    def get(self, request):
        categories = BlogCategory.objects.filter(is_active=True)
        categories_serializers = BlogsCategoriesSerializer(instance=categories, many=True)
        return Response(data=categories_serializers.data, status=status.HTTP_200_OK)
    
   
class DetailBlogCategoryAPIView(APIView):
    def get(self, request, url_name):
        try:
            category = BlogCategory.objects.get(url_name=url_name)
            category_serializer = BlogsCategoriesSerializer(instance=category, many=False,)
            return Response(data=category_serializer.data, status=status.HTTP_200_OK)
        except Blog.DoesNotExist:
            return Response(data={'message': 'category is not found'}, status=status.HTTP_404_NOT_FOUND) 
    

class AddsBlogsCategoriesAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def post(self, request):
        many_is = isinstance(request.data, list)
        categories_serializers = BlogsCategoriesSerializer(data=request.data, many=many_is)
        if categories_serializers.is_valid():
            categories_serializers.save()
            return Response(data=categories_serializers.data, status=status.HTTP_201_CREATED)
        return Response(data=categories_serializers.errors, status=status.HTTP_400_BAD_REQUEST)


class UpdatesBlogsCategoriesAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def post(self, request):
        many_is = isinstance(request.data, list)
        if many_is:
            categories_id = [item['id'] for item in request.data]   
            categories = BlogCategory.objects.filter(is_active=True, id__in=categories_id)
            categories_serializers = UpdateBlogsCategoriesSerializer(instance=categories ,data=request.data, many=True, partial=True)
            if categories_serializers.is_valid():
                categories_serializers.save()
                return Response(data=categories_serializers.data, status=status.HTTP_200_OK)
            return Response(data=categories_serializers.errors, status=status.HTTP_400_BAD_REQUEST)

        else:
            category = BlogCategory.objects.filter(is_active=True, id=request.data.get('id')).first()
            category_serializers = UpdateBlogsCategoriesSerializer(instance=category ,data=request.data, many=False, partial=True)
            if category_serializers.is_valid():
                category_serializers.save()
                return Response(data=category_serializers.data, status=status.HTTP_200_OK)
            return Response(data=category_serializers.errors, status=status.HTTP_400_BAD_REQUEST)
        
        
class DeleteBlogCategoryAPIView(APIView):
    def delete(self, request, pk):
        try:
            BlogCategory.objects.get(id=pk).delete()
            return Response(data={'message': f'{pk} is deleted'}, status=status.HTTP_200_OK)
        except BlogCategory.DoesNotExist as err:
            return Response(data={'message': 'category not found'}, status=status.HTTP_400_BAD_REQUEST)
# endregion BlogCategory Model
    
    
# region BlogTag Model
class BlogsTagsListAPIView(APIView):
    def get(self, request):
        tags = BlogTag.objects.filter(is_active=True)
        tags_serializers = BlogsTagsSerializer(instance=tags, many=True)
        return Response(data=tags_serializers.data, status=status.HTTP_200_OK)
    

class DetailBlogTagAPIView(APIView):
    def get(self, request, pk):
        try:
            tag = BlogTag.objects.get(id=pk)
            tag_serializer = BlogsTagsSerializer(instance=tag, many=False,)
            return Response(data=tag_serializer.data, status=status.HTTP_200_OK)
        except Blog.DoesNotExist:
            return Response(data={'message': 'tag is not found'}, status=status.HTTP_404_NOT_FOUND) 


class AddsBlogsTagsAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def post(self, request):
        many_is = isinstance(request.data, list)
        tags_serializers = BlogsTagsSerializer(data=request.data, many=many_is)
        if tags_serializers.is_valid():
            tags_serializers.save()
            return Response(data=tags_serializers.data, status=status.HTTP_201_CREATED)
        return Response(data=tags_serializers.errors, status=status.HTTP_400_BAD_REQUEST)


class UpdatesBlogsTagsAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def post(self, request):
        many_is = isinstance(request.data, list)
        if many_is:
            tags_id = [item['id'] for item in request.data]   
            tags = BlogTag.objects.filter(is_active=True, id__in=tags_id)
            tags_serializers = UpdateBlogsTagsSerializer(instance=tags ,data=request.data, many=True, partial=True)
            if tags_serializers.is_valid():
                tags_serializers.save()
                return Response(data=tags_serializers.data, status=status.HTTP_200_OK)
            return Response(data=tags_serializers.errors, status=status.HTTP_400_BAD_REQUEST)

        else:
            tag = BlogTag.objects.filter(is_active=True, id=request.data.get('id')).first()
            tag_serializers = UpdateBlogsTagsSerializer(instance=tag ,data=request.data, many=False, partial=True)
            if tag_serializers.is_valid():
                tag_serializers.save()
                return Response(data=tag_serializers.data, status=status.HTTP_200_OK)
            return Response(data=tag_serializers.errors, status=status.HTTP_400_BAD_REQUEST)
        
        
class DeleteBlogTagAPIView(APIView):
    def delete(self, request, pk):
        try:
            BlogTag.objects.get(id=pk).delete()
            return Response(data={'message': f'{pk} is deleted'}, status=status.HTTP_200_OK)
        except BlogTag.DoesNotExist:
            return Response(data={'message': 'tag not found'}, status=status.HTTP_404_NOT_FOUND)  
# endregion BlogTag Model


# region Blog Model
class BlogsListAPIView(APIView):
    def get(self, request):
        blogs = Blog.objects.filter(is_active=True).order_by('id')
        blogs_serializer = BlogsListSerializer(instance=blogs, many=True)
        return Response(data=blogs_serializer.data, status=status.HTTP_200_OK)
    
    
class DetailBlogAPIView(APIView):
    def get(self, request, slug):
        try:
            blog = Blog.objects.get(slug=slug)
            blog_serializer = BlogDetailSerializer(instance=blog, many=False,)
            return Response(data=blog_serializer.data, status=status.HTTP_200_OK)
        except Blog.DoesNotExist:
            return Response(data={'message': 'blog is not found'}, status=status.HTTP_404_NOT_FOUND)
    
    
class AddBlogsAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def post(self, request):
        blogs_serializer = BlogsListSerializer(data=request.data, many=False)
        if blogs_serializer.is_valid():
            blogs_serializer.save()
            return Response(data=blogs_serializer.data, status=status.HTTP_201_CREATEDE)
        return Response(data=blogs_serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UpdateBlogsAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def put(self, request, slug):
        try:
            blog = Blog.objects.get(slug=slug)
            blog_serializer = BlogsListSerializer(instance=blog, data=request.data, many=False, partial=True)
            if blog_serializer.is_valid():
                blog_serializer.save()
                return Response(data=blog_serializer.data, status=status.HTTP_200_OK)
            return Response(data=blog_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Blog.DoesNotExist:
            return Response(data={'message': 'blog is not found'}, status=status.HTTP_404_NOT_FOUND)
            

class DeleteBlogTagAPIView(APIView):
    def delete(self, request, slug):
        try:
            Blog.objects.get(slug=slug).delete()
            return Response(data={'message': f'{slug} is deleted'}, status=status.HTTP_200_OK)
        except Blog.DoesNotExist:
            return Response(data={'message': 'tag not found'}, status=status.HTTP_404_NOT_FOUND)  
# endregion Blog Model


# region BlogSection Model
class BlogsSectionsListAPIView(APIView):
    def get(self, request):
        blogs_sections = BlogSection.objects.filter(is_active=True)
        blogs_sections_serializer = BlogSectionsListSerializer(instance=blogs_sections, many=True)
        return Response(data=blogs_sections_serializer.data, status=status.HTTP_200_OK)
    
    
class DetailBlogSectionAPIView(APIView):
    def get(self, request, pk):
        try:
            blog_section = BlogSection.objects.get(id=pk)
            blog_section_serializer = BlogSectionsListSerializer(instance=blog_section, many=False,)
            return Response(data=blog_section_serializer.data, status=status.HTTP_200_OK)
        except BlogSection.DoesNotExist:
            return Response(data={'message': 'blog section is not found'}, status=status.HTTP_404_NOT_FOUND)
    
    
class AddBlogSectionAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def post(self, request):
        blog_section_serializer = BlogSectionsListSerializer(data=request.data, many=False)
        if blog_section_serializer.is_valid():
            blog_section_serializer.save()
            return Response(data=blog_section_serializer.data, status=status.HTTP_201_CREATED)
        return Response(data=blog_section_serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UpdateBlogSectionAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def put(self, request, pk):
        try:
            blog_section = BlogSection.objects.get(id=pk)
            blog_section_serializer = BlogSectionsListSerializer(instance=blog_section, data=request.data, many=False, partial=True)
            if blog_section_serializer.is_valid():
                blog_section_serializer.save()
                return Response(data=blog_section_serializer.data, status=status.HTTP_200_OK)
            return Response(data=blog_section_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Blog.DoesNotExist:
            return Response(data={'message': 'blog is not found'}, status=status.HTTP_404_NOT_FOUND)
            

class DeleteBlogSectionAPIView(APIView):
    def delete(self, request, pk):
        try:
            BlogSection.objects.get(id=pk).delete()
            return Response(data={'message': f'{pk} is deleted'}, status=status.HTTP_200_OK)
        except Blog.DoesNotExist:
            return Response(data={'message': 'blog section not found'}, status=status.HTTP_404_NOT_FOUND)  
# endregion BlogSection Model


# region BlogComment Model
class BlogsCommentsListAPIView(APIView):
    def get(self, request):
        blogs_comments = BlogComment.objects.filter(is_active=True)
        blogs_comments_serializer = BlogCommentsLisrSerializer(instance=blogs_comments, many=True)
        return Response(data=blogs_comments_serializer.data, status=status.HTTP_200_OK)
    
    
class DetailBlogsCommentsAPIView(APIView):
    def get(self, request, pk):
        try:
            blog_comment = BlogComment.objects.get(id=pk)
            blog_comment_serializer = BlogCommentsLisrSerializer(instance=blog_comment, many=False,)
            return Response(data=blog_comment_serializer.data, status=status.HTTP_200_OK)
        except BlogComment.DoesNotExist:
            return Response(data={'message': 'blog comment is not found'}, status=status.HTTP_404_NOT_FOUND)
    
    
class AddBlogCommentAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (AllowAny,)
    def post(self, request):
        blog_comment_serializer = BlogCommentsLisrSerializer(data=request.data, many=False, context={'request': request})
        if blog_comment_serializer.is_valid():
            blog_comment_serializer.save()
            return Response(data=blog_comment_serializer.data, status=status.HTTP_201_CREATED)
        return Response(data=blog_comment_serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UpdateBlogCommentAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAuthor)
    def put(self, request, pk):
        try:
            blog_comment = BlogComment.objects.get(id=pk)
            self.check_object_permissions(request, blog_comment)
            blog_comment_serializer = BlogCommentsLisrSerializer(instance=blog_comment, data=request.data, many=False, partial=True)
            if blog_comment_serializer.is_valid():
                blog_comment_serializer.save()
                return Response(data=blog_comment_serializer.data, status=status.HTTP_200_OK)
            return Response(data=blog_comment_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Blog.DoesNotExist:
            return Response(data={'message': 'blog comment is not found'}, status=status.HTTP_404_NOT_FOUND)
            

class DeleteBlogCommentAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAuthor)
    def delete(self, request, pk):
        try:
            blog_comment = BlogComment.objects.get(id=pk)
            self.check_object_permissions(request, blog_comment)
            blog_comment.delete()
            return Response(data={'message': f'{pk} is deleted'}, status=status.HTTP_200_OK)
        except Blog.DoesNotExist:
            return Response(data={'message': 'blog comment not found'}, status=status.HTTP_404_NOT_FOUND)  
# endregion BlogComment Model


# region BlogCommentReaction Model
class BlogCommentReactionsListAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def get(self, request):
        blog_comment_reactions = BlogCommentReaction.objects.filter(is_active=True)
        blog_comment_reactions_serializer = BlogCommentReactionsListSerializer(instance=blog_comment_reactions, many=True)
        return Response(data=blog_comment_reactions_serializer.data, status=status.HTTP_200_OK)
    
    
class DetailBlogCommentReactionAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def get(self, request, pk):
        try:
            blog_comment_reaction = BlogCommentReaction.objects.get(id=pk)
            blog_comment_reaction_serializer = BlogCommentReactionsListSerializer(instance=blog_comment_reaction, many=False,)
            return Response(data=blog_comment_reaction_serializer.data, status=status.HTTP_200_OK)
        except BlogCommentReaction.DoesNotExist:
            return Response(data={'message': 'blog comment reaction is not found'}, status=status.HTTP_404_NOT_FOUND)
    
    
class AddBlogCommentReactionAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)
    def post(self, request):
        blog_comment_reaction_serializer = BlogCommentReactionsListSerializer(data=request.data, many=False, context={'request': request})
        if blog_comment_reaction_serializer.is_valid():
            blog_comment_reaction_serializer.save()
            return Response(data=blog_comment_reaction_serializer.data, status=status.HTTP_201_CREATED)
        return Response(data=blog_comment_reaction_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            

class DeleteBlogCommentReactionAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsUser)
    def delete(self, request, pk):
        try:
            blog_comment_reaction = BlogCommentReaction.objects.get(id=pk)
            self.check_object_permissions(request, blog_comment_reaction)
            blog_comment_reaction.delete()
            return Response(data={'message': f'{pk} is deleted'}, status=status.HTTP_200_OK)
        except Blog.DoesNotExist:
            return Response(data={'message': 'blog comment reaction not found'}, status=status.HTTP_404_NOT_FOUND)  
# endregion BlogCommentReaction Model


# region BlogLike Model
class BloglikesListAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def get(self, request):
        blog_likes = BlogLike.objects.filter(is_active=True)
        blog_likes_serializer = BlogLikesListSerializer(instance=blog_likes, many=True)
        return Response(data=blog_likes_serializer.data, status=status.HTTP_200_OK)
    
    
class DetailBlogLikeAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def get(self, request, pk):
        try:
            blog_like = BlogLike.objects.get(id=pk)
            blog_like_serializer = BlogLikesListSerializer(instance=blog_like, many=False,)
            return Response(data=blog_like_serializer.data, status=status.HTTP_200_OK)
        except BlogLike.DoesNotExist:
            return Response(data={'message': 'blog like is not found'}, status=status.HTTP_404_NOT_FOUND)
    
    
class AddBlogLikeAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)
    def post(self, request):
        blog_like_serializer = BlogLikesListSerializer(data=request.data, many=False, context={'request': request})
        if blog_like_serializer.is_valid():
            blog_like_serializer.save()
            return Response(data=blog_like_serializer.data, status=status.HTTP_201_CREATED)
        return Response(data=blog_like_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            

class DeleteBlogLikeAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsUser)
    def delete(self, request, pk):
        try:
            blog_like = BlogLike.objects.get(id=pk)
            self.check_object_permissions(request, blog_like)
            blog_like.delete()
            return Response(data={'message': f'{pk} is deleted'}, status=status.HTTP_200_OK)
        except BlogLike.DoesNotExist:
            return Response(data={'message': 'blog like not found'}, status=status.HTTP_404_NOT_FOUND)  
# endregion BlogLike Model


# region BlogLike Model
class BlogViewsListAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def get(self, request):
        blog_views = BlogView.objects.filter(is_active=True)
        blog_views_serializer = BlogViewsListSerializer(instance=blog_views, many=True)
        return Response(data=blog_views_serializer.data, status=status.HTTP_200_OK)
    
    
class DetailBlogViewAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated, IsAdminUser)
    def get(self, request, pk):
        try:
            blog_view = BlogView.objects.get(id=pk)
            blog_view_serializer = BlogViewsListSerializer(instance=blog_view, many=False,)
            return Response(data=blog_view_serializer.data, status=status.HTTP_200_OK)
        except BlogView.DoesNotExist:
            return Response(data={'message': 'blog view is not found'}, status=status.HTTP_404_NOT_FOUND)
    
    
class AddBlogViewAPIView(APIView):
    authentication_classes = ()
    permission_classes = (AllowAny,)
    def post(self, request):
        blog_view_serializer = BlogViewsListSerializer(data=request.data, many=False, context={'request': request})
        if blog_view_serializer.is_valid():
            blog_view_serializer.save()
            return Response(data=blog_view_serializer.data, status=status.HTTP_201_CREATED)
        return Response(data=blog_view_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
# endregion BlogLike Model
