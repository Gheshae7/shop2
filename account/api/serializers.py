from rest_framework import serializers
from account.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('email', 'username', 'password',)
        extra_kwargs = {
            'email': {'required': True},
            'username': {'required': True},
            'password': {'required': True, 'write_only': True},
        }
        
    def create(self, validated_data):
        new_user = User.objects.create(email=validated_data.get('email'), username=validated_data.get('username'))
        new_user.set_password(validated_data.get('password'))
        new_user.save()
        return new_user
    
    
class UserProfileSerializer(serializers.ModelSerializer):
    avatar = serializers.SerializerMethodField()
    class Meta:
        model = User
        exclude = ('last_login', 'password', 'is_superuser', 'is_staff', 'email_active_code', 'groups', 'user_permissions')
        
    def get_avatar(self, obj):
        avatar_url = obj.avatar.url if obj.avatar else None
        if avatar_url is not None:
            request = self.context.get('request')
            return request.build_absolute_uri(avatar_url)
        return None
        