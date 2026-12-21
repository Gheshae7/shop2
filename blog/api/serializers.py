from rest_framework import serializers
from blog.models import BlogCategory, BlogTag, Blog, BlogSection, BlogComment, BlogCommentReaction, BlogLike, BlogView
from product.models import Product
from django.db.models import Count
from account.models import User


# region Nested
class BlogSectionsListSerializerForNested(serializers.ModelSerializer):
    class Meta:
        model = BlogSection
        fields = ('title', 'content', 'order',)
        

class BlogCommentsLisrSerializerForNested(serializers.ModelSerializer):
    parent = serializers.PrimaryKeyRelatedField(queryset=BlogComment.objects.filter(is_active=True), many=False, required=False, allow_null=True)
    author = serializers.SlugRelatedField(slug_field='username' ,queryset=User.objects.filter(is_active=True), many=False, required=False, allow_null=True)
    class Meta:
        model = BlogComment
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'id',)
# endregion Nested


# region BlogCategory Model
class BlogCategoryListSerializer(serializers.ListSerializer):

    def run_child_validation(self, data):
        category_id = data.get('id')
        category = next((item for item in self.instance if item.id == category_id), None)
        if category is None:
            raise serializers.ValidationError(
                f'Category with id {category_id} not found.'
            )
        self.child.instance = category
        return super().run_child_validation(data)
    
    def update(self, instance, validated_data):
        category_mapping = {
            category.id: category
            for category in instance
        }
        updated_categories = []
        for data in validated_data:
            category_id = data['id']
            category = category_mapping.get(category_id)
            if category is None:
                raise serializers.ValidationError(
                    f'Category with id {category_id} not found.'
                )
            updated_categories.append(self.child.update(category, data))
        return updated_categories


class BlogsCategoriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogCategory
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'id')
        extra_kwargs = {
            'is_active': {'required': True, 'write_only': True},
            'name': {'required': True, 'max_length': 120},
            'url_name': {'required': True, 'max_length': 120},
        }
        
        
class UpdateBlogsCategoriesSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField()
    class Meta:
        model = BlogCategory
        exclude = ('created_at', 'updated_at',)
        extra_kwargs = {
            'is_active': {'write_only': True},
            'name': {'max_length': 120, 'write_only': True},
            'url_name': {'required': True ,'max_length': 120, 'write_only': True},
        }
        list_serializer_class = BlogCategoryListSerializer
# endregion BlogCategory Model


# region BlogTag Model
class BlogTagListSerializer(serializers.ListSerializer):

    def run_child_validation(self, data):
        tag_id = data.get('id')
        tag = next((item for item in self.instance if item.id == tag_id), None)
        if tag is None:
            raise serializers.ValidationError(
                f'Tag with id {tag_id} not found.'
            )
        self.child.instance = tag
        return super().run_child_validation(data)
    
    def update(self, instance, validated_data):
        tag_mapping = {
            tag.id: tag
            for tag in instance
        }
        updated_tags = []
        for data in validated_data:
            tag_id = data['id']
            tag = tag_mapping.get(tag_id)
            if tag is None:
                raise serializers.ValidationError(
                    f'Tag with id {tag_id} not found.'
                )
            updated_tags.append(self.child.update(tag, data))
        return updated_tags


class BlogsTagsSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogTag
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'id')
        extra_kwargs = {
            'is_active': {'required': True, 'write_only': True},
            'name': {'required': True, 'max_length': 100},
        }
        
        
class UpdateBlogsTagsSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField()
    class Meta:
        model = BlogTag
        exclude = ('created_at', 'updated_at',)
        extra_kwargs = {
            'is_active': {'write_only': True},
            'name': {'max_length': 100, 'write_only': True},
        }
        list_serializer_class = BlogTagListSerializer
# endregion BlogTag Model


# region Blog Model
class BlogsListSerializer(serializers.ModelSerializer):
    tag = serializers.SlugRelatedField(slug_field='name', many=True, queryset=BlogTag.objects.filter(is_active=True),)
    category = serializers.SlugRelatedField(slug_field='url_name', queryset=BlogCategory.objects.filter(is_active=True),)
    product = serializers.SlugRelatedField(slug_field='slug', many=True, queryset=Product.objects.filter(is_active=True),)
    count_view = serializers.SerializerMethodField()
    count_like = serializers.SerializerMethodField()
    
    class Meta:
        model = Blog
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'id', 'slug')
        extra_kwargs = {
            'name': {'max_length': 450, 'required': True},
            'short_text': {'max_length': 600, 'required': True},
            'summary': {'required': True},
            'reading_time': {'required': True},
            'image': {'required': True},
            'tag': {'required': False},
            'category': {'required': False},
            'product': {'required': False},
        }
    
    def get_image(self, obj):
        image_url = obj.image.url
        if image_url:
            request = self.context.get('request')
            return request.build_absolute_uri(image_url)
        return ''
    
    
    def get_count_view(self, obj):
        return obj.count_views.count()
    

    def get_count_like(self, obj):
        return obj.count_likes.count()
    

class BlogDetailSerializer(serializers.ModelSerializer):
    tag = serializers.SlugRelatedField(slug_field='name', many=True, queryset=BlogTag.objects.filter(is_active=True),)
    category = serializers.SlugRelatedField(slug_field='url_name', queryset=BlogCategory.objects.filter(is_active=True),)
    product = serializers.SlugRelatedField(slug_field='slug', many=True, queryset=Product.objects.filter(is_active=True),)
    blog_sections = BlogSectionsListSerializerForNested(many=True)
    blog_comments = BlogCommentsLisrSerializerForNested(many=True)
    count_view = serializers.SerializerMethodField()
    count_like = serializers.SerializerMethodField()
    
    class Meta:
        model = Blog
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'id', 'slug')
        extra_kwargs = {
            'name': {'max_length': 450, 'required': True},
            'short_text': {'max_length': 600, 'required': True},
            'summary': {'required': True},
            'reading_time': {'required': True},
            'image': {'required': True},
            'tag': {'required': False},
            'category': {'required': False},
            'product': {'required': False},
        }
    
    def get_image(self, obj):
        image_url = obj.image.url
        if image_url:
            request = self.context.get('request')
            return request.build_absolute_uri(image_url)
        return ''
    
    
    def get_count_view(self, obj):
        return obj.count_views.count()
    

    def get_count_like(self, obj):
        return obj.count_likes.count()
# endregion Blog Model


# region BlogSection Model
class BlogSectionsListSerializer(serializers.ModelSerializer):
    blog = serializers.SlugRelatedField(slug_field='name', queryset=Blog.objects.filter(is_active=True))
    
    class Meta:
        model = BlogSection
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'id',)
        extra_kwargs = {
            'blog' : {'required': True},
            'title': {'max_length': 250, 'required': True},
            'content': {'required': True},
            'order': {'required': False},
        }
# endregion BlogSection Model


# region BlogComment Model
class BlogCommentsLisrSerializer(serializers.ModelSerializer):
    blog = serializers.SlugRelatedField(slug_field='name', queryset=Blog.objects.filter(is_active=True), many=False, required=True)
    parent = serializers.PrimaryKeyRelatedField(queryset=BlogComment.objects.filter(is_active=True), many=False, required=False, allow_null=True)
    author = serializers.SlugRelatedField(slug_field='username' ,queryset=User.objects.filter(is_active=True), many=False, required=False, allow_null=True)
    count_reaction = serializers.SerializerMethodField(read_only=True)
    class Meta:
        model = BlogComment
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'id', 'is_active')
        extra_kwargs = {
            'text': {'required': True, 'max_length': 255},
            'rating': {'required': False,},
            'author': {'required': False,},
            'name': {'required': False,  'max_length': 100},
        }
        
    def validate(self, attrs):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            attrs['author'] = request.user
        return attrs
    
    
    def get_count_reaction(self, obj):
        return obj.blog_reactions.count()
# endregion BlogComment Model


# region BlogCommentReaction Model
class BlogCommentReactionsListSerializer(serializers.ModelSerializer):
    comment = serializers.PrimaryKeyRelatedField(queryset=BlogComment.objects.filter(is_active=True), many=False, required=True, allow_null=False)
    class Meta:
        model = BlogCommentReaction
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'id', 'is_active', 'user')
        
    def create(self, validated_data):
        request = self.context.get('request')
        return BlogCommentReaction.objects.create(user=request.user, **validated_data)
        
    def validate(self, attrs):
        comment = attrs['comment']
        user = self.context['request'].user
        if BlogCommentReaction.objects.filter(comment=comment, user=user).exists():
            raise serializers.ValidationError('شما قبلاً به این کامنت واکنش داده‌اید.')
        return attrs
# endregion BlogCommentReaction Model


# region BlogCommentReaction Model
class BlogLikesListSerializer(serializers.ModelSerializer):
    blog = serializers.SlugRelatedField(slug_field='name', queryset=Blog.objects.filter(is_active=True), many=False, required=True, allow_null=False)
    class Meta:
        model = BlogLike
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'id', 'is_active', 'user')
        
        
    def create(self, validated_data):
        request = self.context.get('request')
        return BlogLike.objects.create(user=request.user, **validated_data)
        
        
    def validate(self, attrs):
        blog = attrs['blog']
        user = self.context['request'].user
        if BlogLike.objects.filter(blog=blog, user=user).exists():
            raise serializers.ValidationError('شما قبلاً این مقاله را لایک کردید')
        return attrs
# endregion BlogCommentReaction Model


# region BlogCommentReaction Model
class BlogViewsListSerializer(serializers.ModelSerializer):
    blog = serializers.SlugRelatedField(slug_field='name', queryset=Blog.objects.filter(is_active=True), many=False, required=True, allow_null=False)
    class Meta:
        model = BlogView
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'id', 'is_active', 'ip')
        
        
    def create(self, validated_data):
        request = self.context.get('request')
        ip_address = request.META.get('REMOTE_ADDR')
        return BlogView.objects.create(ip=ip_address, **validated_data)
        
        
    def validate(self, attrs):
        blog = attrs['blog']
        request = self.context['request']
        ip_address = request.META.get('REMOTE_ADDR')
        if BlogView.objects.filter(blog=blog, ip=ip_address).exists():
            raise serializers.ValidationError(f'این ویو با این IP {ip_address} و برای بلاگ {blog.name} ثبت شده است')
        return attrs
# endregion BlogCommentReaction Model
