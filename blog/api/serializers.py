from rest_framework import serializers
from blog.models import BlogCategory, BlogTag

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
