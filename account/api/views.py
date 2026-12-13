from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework import status
from rest_framework.views import APIView
from .serializers import UserSerializer, UserProfileSerializer, ChangePasswordSerializer, ForgetPasswordSerializer, ResetPasswordSerializer
from account.models import User
from django.db.models import Q
from rest_framework.authtoken.models import Token
from account.tasks.send_emails import send_email
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_decode


class RegisterAccountAPIView(APIView):
    serializer_class = UserSerializer
    
    def post(self, request):
        try:
            current_user = User.objects.get(Q(email=request.data.get('email')) | Q(email=request.data.get('username')))
            return Response(data={'user': f"is Exists {current_user.username} {current_user.email}"})
        except:
            user_serializer = UserSerializer(data=request.data)
            if user_serializer.is_valid():
                user =  user_serializer.save()
                token, created = Token.objects.get_or_create(user=user)
                # send_email.apply_async(args=['فعالسازی حساب کاربری', user.email, {'email_active_code': user.email_active_code}, 'account/emails/activate_account.html'])
                return Response({
                    "message": "حساب کاربری با موفقیت ساخته شد. برای فعالسازی حساب ایمیل خود را چک کنید.",
                    "token": token.key,
                    "user": user_serializer.data
                }, status=status.HTTP_201_CREATED)
            return Response(user_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        

class ProfileAccountAPIView(APIView):
    serializer_class = UserProfileSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)
    
    def post(self, request):
        profile_serializer = UserProfileSerializer(request.user, context={'request': request})
        return Response(data=profile_serializer.data, status=status.HTTP_200_OK)


class ProfileUpdateAccountAPIView(APIView):
    serializer_class = UserProfileSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)
    
    def put(self, request):
        profile_serializer = UserProfileSerializer(data=request.data, instance=request.user, partial=True)
        if profile_serializer.is_valid():
            profile_serializer.save()
            return Response(data=profile_serializer.data, status=status.HTTP_200_OK)
        return Response(data=profile_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        

class ChangePasswordAccountAPIView(APIView):
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)
    serializer_class = ChangePasswordSerializer

    def put(self, request):
        serializer = ChangePasswordSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = request.user
        new_password = serializer.validated_data['new_password']
        with transaction.atomic():
            user.set_password(new_password)
            user.save()
            user.auth_token.delete()
            new_token = Token.objects.create(user=user)
        return Response(data={'message': 'رمز عبور با موفقیت تغییر کرد.', 'token': new_token.key},
            status=status.HTTP_200_OK
        )
        
        
class ForgetPasswordAccountAPIView(APIView):
    def get(self, request):
        forget_serializer = ForgetPasswordSerializer(data=request.data)
        if forget_serializer.is_valid():
            user = forget_serializer.validated_data.get('user')
            token_generate = PasswordResetTokenGenerator()
            uid = urlsafe_base64_encode(force_bytes(user.pk))
            token = token_generate.make_token(user)
            # send email
            return Response(data={'token': token, 'uid': uid,
                                  'message': 'اگر کاربری وجود داشته باشد برای آن ایمیل بازیابی کلمه عبور ارسال می کنیم'}, status=status.HTTP_202_ACCEPTED)
        return Response(data=forget_serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ResetPasswordAccountAPIView(APIView):
    def post(self, request, uid, token):
        reset_serializer = ResetPasswordSerializer(data=request.data)

        if not reset_serializer.is_valid():
            return Response(data=reset_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            user_id = urlsafe_base64_decode(uid).decode()
            user = User.objects.filter(pk=user_id).first()
        except (ValueError, TypeError, UnicodeDecodeError):
            return Response({'message': 'لینک بازیابی نامعتبر است.'}, status=status.HTTP_400_BAD_REQUEST)

        if user is None:
            return Response({'message': 'لینک بازیابی نامعتبر است.'}, status=status.HTTP_400_BAD_REQUEST)
        
        reset_token = PasswordResetTokenGenerator()
        if not reset_token.check_token(user, token):  
            return Response({'message': 'لینک بازیابی نامعتبر یا منقضی شده است.'}, status=status.HTTP_400_BAD_REQUEST)

        with transaction.atomic():

            user.set_password(
                reset_serializer.validated_data['new_password']
            )
            user.save()
            Token.objects.filter(user=user).delete()
            Token.objects.create(user=user)

        return Response({'message': 'رمز عبور با موفقیت تغییر کرد.'}, status=status.HTTP_200_OK)
           