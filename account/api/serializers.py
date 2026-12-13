from rest_framework import serializers
from account.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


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
        read_only_fields = ('email', 'date_joined')
        
    def get_avatar(self, obj):
        avatar_url = obj.avatar.url if obj.avatar else None
        if avatar_url is not None:
            request = self.context.get('request')
            return request.build_absolute_uri(avatar_url)
        return None
    
    
    def validate_username(self, value):
        users = User.objects.filter(username=value)

        if self.instance:
            users = users.exclude(pk=self.instance.pk)

        if users.exists():
            raise serializers.ValidationError(
                'این نام کاربری قبلاً استفاده شده است.'
            )
        return value
    
    
    def validate_email(self, value):
        users = User.objects.filter(email=value)

        if self.instance:
            users = users.exclude(pk=self.instance.pk)

        if users.exists():
            raise serializers.ValidationError(
                'این ایمیل قبلا استفاده شده است.'
            )
        return value
        
        
# class ChangePasswordSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ('password', 'confirm_password')     
#     confirm_password = serializers.CharField(max_length=512, write_only=True)
    
    
#     def validate_confirm_password(self, value):
#         if self.validated_data.get('password') == value:
#             return True
#         return serializers.ValidationError('رمز عبور و تکرار رمز عبور با هم یکی نمی باشند')
    
    
    
    from rest_framework import serializers


class ChangePasswordSerializer(serializers.Serializer):
    current_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)
    

    def validate(self, attrs):
        user = self.context['request'].user

        if not user.check_password(attrs['current_password']):
            raise serializers.ValidationError({
                'current_password': 'رمز عبور فعلی اشتباه است.'
            })

        if attrs['new_password'] != attrs['confirm_password']:
            raise serializers.ValidationError({
                'confirm_password': 'رمز عبور جدید و تکرار آن یکسان نیستند.'
            })

        try:
            validate_password(attrs['new_password'], user=user)
        except ValidationError as error:
            raise serializers.ValidationError({
                'new_password': error.messages
            })

        return attrs    


class ForgetPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField(write_only=True)
    
    
    def validate(self, attrs):
        user = User.objects.filter(email=attrs['email']).first()
        if not user:
            raise serializers.ValidationError({
                'email': 'اگر کاربری وجود داشته باشد برای آن ایمیل بازیابی کلمه عبور ارسال می کنیم'
            })
        attrs['user'] = user
        return attrs
    

class ResetPasswordSerializer(serializers.Serializer):
    new_password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)
    

    def validate(self, attrs):
        if attrs['new_password'] != attrs['confirm_password']:
            raise serializers.ValidationError({
                'confirm_password': 'رمز عبور جدید و تکرار آن یکسان نیستند.'
            })

        try:
            validate_password(attrs['new_password'])
        except ValidationError as error:
            raise serializers.ValidationError({
                'new_password': error.messages
            })

        return attrs
