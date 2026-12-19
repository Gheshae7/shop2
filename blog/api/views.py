from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.authentication import TokenAuthentication
from .serializers import BlogsCategoriesSerializer, UpdateBlogsCategoriesSerializer
from blog.models import BlogCategory
from rest_framework import status 


class BlogsCategoriesListAPIView(APIView):
    def get(self, request):
        categories = BlogCategory.objects.filter(is_active=True)
        categories_serializers = BlogsCategoriesSerializer(instance=categories, many=True)
        return Response(data=categories_serializers.data, status=status.HTTP_200_OK)
    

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
            return Response(data={'message': '{pk} is deleted'}, status=status.HTTP_200_OK)
        except BlogCategory.DoesNotExist as err:
            return Response(data={'message': 'category not found'}, status=status.HTTP_400_BAD_REQUEST)
       