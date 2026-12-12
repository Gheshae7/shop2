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
        