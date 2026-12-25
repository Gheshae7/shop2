from django.shortcuts import render, redirect
from django.urls import reverse
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.views import View
from .forms import LoginForm, RegisterForm, ForgetForm, ResetForm, ProfileUserForm
from django.contrib import messages
from account.models import User
from django.contrib.auth import login, logout
from django.utils.crypto import get_random_string
from .tasks.send_emails import send_email
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_decode
from .token import account_activation_token



class LoginRegisterView(View):
    """This class is for displaying the user login and registration form"""
    
    def get(self, request: HttpRequest) -> HttpResponse:
        login_form: LoginForm = LoginForm()
        register_form: RegisterForm = RegisterForm()
        context = {
            'login_form': login_form,
            'register_form': register_form,
        }
        return render(request, 'account/login_register.html', context)
    

def get_user(email: str,) -> User:
    """This function for get user"""
    
    try:
        user: User = User.objects.get(email__exact=email, is_active=True)
        # returned user
        return user
    except User.DoesNotExist:
        raise User.DoesNotExist('کاربری پیدا نشد')

    
def login_account(request: HttpRequest) -> HttpResponseRedirect:
    """This function for logining users"""

    if request.method == 'POST':
        # if the user is logged in
        if request.user.is_authenticated:
            messages.error(request, 'لطفا از اکانت خود خارج شوید و مجدد تست کنید')
            return redirect(request.META.get('HTTP_REFERER') or reverse('account:login_register_page'))
        login_form: LoginForm = LoginForm(request.POST)
        if login_form.is_valid():
            try:
                # User login
                current_user: User = get_user(email=login_form.cleaned_data['email'])
                if current_user.check_password(login_form.cleaned_data['password']):
                    # login
                    login(request, current_user)
                    messages.success(request, 'با موفقیت وارد حساب کاربری خود شده اید')
                    return redirect(reverse('home:home_page'))

                else:
                    # User not found
                    messages.error(request, 'کاربری با این مشخصات یافت نشد')
                    return redirect(reverse('account:login_register_page'))

            # Any error
            except User.DoesNotExist:
                messages.error(request, 'کاربری با این مشخصات یافت نشد یا حساب کاربری غیرفعال است')
                return redirect(reverse('account:login_register_page'))
  
  
def register_account(request: HttpRequest) -> HttpResponseRedirect:
    """This Function for registering users"""
    
    if request.method == 'POST':
        register_form = RegisterForm(request.POST)
        if register_form.is_valid():
            try:
                # User Found so new user cannot be registered
                currrent_user = User.objects.get(email=register_form.cleaned_data.get('email'))
                messages.error(request, 'کاربری با این مشخصات وجود دارد')
                return redirect(request.META.get('HTTP_REFERER') or reverse('account:login_register_page'))
            # User not found so new user can be regestered
            except User.DoesNotExist:
                password: str = register_form.cleaned_data.get('password')
                try:
                    validate_password(password)
                    confirm_password: str = register_form.cleaned_data.get('confirm_password')
                    # Checking password and confirm password 
                    if password == confirm_password:
                        # Create and svae new user
                        username = register_form.cleaned_data.get('email').split('@')[0]
                        new_user: User = User.objects.create(email=register_form.cleaned_data.get('email'), is_active=False, username=username)
                        new_user.set_password(password)
                        new_user.save(update_fields=['password'])
                        uid = urlsafe_base64_encode(force_bytes(new_user.id))
                        activate_token = account_activation_token.make_token(new_user)
                        relative_url = reverse('account:activate_account', kwargs={'activate_token': activate_token, 'uid': uid})
                        absolute_url = request.build_absolute_uri(relative_url)
                        # Send an email to the user to activate their account.
                        send_email.apply_async(args=['فعالسازی حساب کاربری', new_user.email, {'absolute_url': absolute_url}, 'account/emails/activate_account.html'])
                        messages.success(request, 'حساب کاربری با موفقیت ساخته شد. جهت فعالسازی حساب کاربری خود به بخش صندوق دریافت ایمیل خود مراجعه کنید')
                        return redirect(request.META.get('HTTP_REFERER') or reverse('account:login_register_page'))
                    else:
                        # Password != confirm password
                        messages.error(request, 'رمز عبور و تکرار رمز عبور یکی نیستند لطفا دقت فرمایید')
                        return redirect(request.META.get('HTTP_REFERER') or reverse('account:login_register_page'))
                except ValidationError:
                    messages.error(request ,'رمر عبور باید شامل حروف بزرگ و کوچک انگلیسی و حداقل یک عدد و حداقل یک کاراکتر خاص باشد.')
                    return redirect(reverse('account:login_register_page'))
        else:
            # Any error
            messages.error(request, 'رمز عبور باید شامل حروف انگلیسی بزرگ و کوچک و عدد باشد')
            return redirect(request.META.get('HTTP_REFERER') or reverse('account:login_register_page'))


def activate_account(request: HttpRequest, uid: str, activate_token: str) -> HttpResponseRedirect:
    """This function for activate account users"""

    try:
        # activate user account
        pk_user = urlsafe_base64_decode(uid).decode()
        current_user: User = User.objects.get(id=pk_user)
        activate_token = account_activation_token.check_token(token=activate_token, user=current_user)
        if activate_token is True:
            current_user.is_active = True
            current_user.save()
        # User account successfully activated
            messages.success(request, 'حساب کاربری شما با موفقیت فعال شد')
            return redirect(reverse('account:login_register_page'))
        else:
            messages.error(request, 'توکن شما منقضی شده است')
            return redirect(reverse('home:home_page')) 
    # User not found so cannot be activated account
    except User.DoesNotExist:
        messages.error(request ,'حساب کاربری پیدا نشد مجدد امتحان فرمایید')
        return redirect(reverse('account:login_register_page'))
     
    
def logout_account(request: HttpRequest) -> HttpResponseRedirect:
    """This function for logouting users"""
    
    # If the user is logged in, then log them out.
    if request.user.is_authenticated:
        # logout
        logout(request)
        messages.success(request, 'با موفقیت از حساب کاربری خود خارج شدید')
        return redirect(request.META.get('HTTP_REFERER') or reverse('home:home_page'))
    else:
        # Any error
        messages.error(request, 'شما اصلا در حساب کاربری خود نیستید که بخواهید از حساب خود خارج شوید')
        return redirect(request.META.get('HTTP_REFERER') or reverse('home:home_page'))


class ForgetPassword(View):
    def get(self, request: HttpRequest) -> HttpResponse:
        forget_form = ForgetForm
        context = {
            'forget_form': forget_form
        }
        return render(request, 'account/forget_password.html', context)
    
    
    def post(self, request: HttpRequest) -> HttpResponseRedirect:
        forget_form = ForgetForm(request.POST)
        if forget_form.is_valid():
            try:
                # User found so send email to user for reset password
                current_user = get_user(email=forget_form.cleaned_data.get('email'))
                uid = urlsafe_base64_encode(force_bytes(current_user.id))
                token_generate = PasswordResetTokenGenerator()
                reset_password_token = token_generate.make_token(current_user)
                # Send email to recover account password
                relative_url = reverse('account:reset_password_page', kwargs={'reset_password_token': reset_password_token, 'uid': uid})
                absolute_url = request.build_absolute_uri(relative_url)
                send_email.apply_async(args=['بازیابی کلمه عبور', current_user.email, {'absolute_url': absolute_url}, 'account/emails/reset_password.html'])
                messages.success(request, 'ایمیلی جهت بازیابی کلمه عبور به شما ارسال شد')
                return redirect(reverse('account:login_register_page'))
            # User not found
            except User.DoesNotExist:
                messages.error(request, 'کاربری با این مشخصات وجود ندارد')
                return redirect(reverse('account:forget_password_page'))
        else:
            # Any error
            messages.error(request, 'مشکلی پیش آمد مجدد تست فرمایید')
            return redirect(reverse('account:forget_password_page'))


class ResetPassword(View):
    def get(self, request: HttpRequest, uid: str, reset_password_token: str) -> HttpResponse | HttpResponseRedirect:
        try:
            pk_user = urlsafe_base64_decode(uid).decode()
            current_user = User.objects.get(id=pk_user, is_active=True)
            token = PasswordResetTokenGenerator()
            check_token = token.check_token(token=reset_password_token, user=current_user)
            if check_token is True:
                reset_form = ResetForm
                context = {
                    'reset_form': reset_form,
                    'reset_password_token': reset_password_token,
                    'uid': uid,
                }
                return render(request, 'account/reset_password.html', context)
            else:
                messages.error(request ,'توکن شما منقضی شده است')
                return redirect(reverse('account:forget_password_page'))
        except User.DoesNotExist:
            messages.error(request, 'کاربر مورد نظر پیدا نشد.')
            return redirect(reverse('account:forget_password_page'))        
        
    def post(self ,request: HttpRequest, uid: str, reset_password_token: str) -> HttpResponseRedirect:
        try: 
            # User found so user can be reset password
            pk_user = urlsafe_base64_decode(uid).decode()
            current_user: User = User.objects.get(pk=pk_user, is_active=True)
            token = PasswordResetTokenGenerator()
            check_token = token.check_token(token=reset_password_token, user=current_user)
            if check_token is True:
                reset_form = ResetForm(request.POST)
                if reset_form.is_valid():
                    password = reset_form.cleaned_data.get('password')
                    confirm_password = reset_form.cleaned_data.get('confirm_password')
                    try:
                        validate_password(password)
                        # Checking password and confirm password
                        if password == confirm_password:
                            # reset password
                            current_user.set_password(password)
                            current_user.save()
                            messages.success(request, 'رمز عبور شما با موفقیت بازیابی شد')
                            return redirect(reverse('account:login_register_page'))
                        else:
                            # Password != confirm password
                            messages.error(request, 'رمز عبور و تکرار رمز عبور یکی نیستند لطفا دقت فرمایید')
                            return redirect(reverse('account:reset_password_page', kwargs={'reset_password_token': reset_password_token, 'uid': uid}))
                    except ValidationError: 
                        messages.error(request,'رمر عبور باید شامل حروف بزرگ و کوچک انگلیسی و حداقل یک عدد و حداقل یک کاراکتر خاص باشد.')
                        return redirect(reverse('account:reset_password_page', kwargs={'reset_password_token': reset_password_token, 'uid': uid}))
                else:
                    # Any error
                    messages.error(request, 'رمز عبور باید شامل حروف انگلیسی بزرگ و کوچک و عدد باشد')
                    return redirect(reverse('account:reset_password_page', kwargs={'reset_password_token': reset_password_token, 'uid': uid}))
            else:
                messages.error(request ,'توکن شما منقضی شده است')
                return redirect(reverse('account:forget_password_page'))

        except User.DoesNotExist:
            # User not found so user cannot be reset password
            messages.error(request, 'کاربر مورد نظر پیدا نشد لطفا مجدد امتحان کنید')
            return redirect(reverse('account:forget_password_page'))     
   

class ProfileView(View):
    """This function for show user profile"""
    
    def get(self, request: HttpResponse) -> HttpResponse | HttpResponseRedirect:
        if request.user.is_authenticated:
            # show user profile
            current_user = request.user
            profile_form = ProfileUserForm(instance=current_user)
            context = {
                'profile_form': profile_form,
                'user': current_user,
            }
            return render(request, 'account/profile.html', context)
        else:
            # user not login
            messages.error(request, 'برای دیدن پروفایل خود در سایت ابتدا وارد حساب کاربری خود شوید')
            return redirect(reverse('account:login_register_page'))
    
    
    def post(self, request: HttpRequest) -> HttpResponseRedirect:
        if request.user.is_authenticated:
            # get user
            current_user = request.user
            profile_form = ProfileUserForm( request.POST, request.FILES, instance=current_user)
            if profile_form.is_valid():
                email = profile_form.cleaned_data.get('email')
                if current_user.email == email:
                    # update profile
                    profile_form.save()
                    messages.success(request, 'پروفایل شما آپدیت شد')
                    return redirect(reverse('account:profile_page'))
                else:
                    # cannot be change email
                    messages.info(request, 'نمیتوانید ایمیل را تغییر دهید')
                    return redirect(reverse('account:profile_page'))
            else:
                # The username must be different
                messages.error(request, 'نام کاربری باید متفاوت باشد')
                return redirect(reverse('account:profile_page'))

        else:
            # user not login
            messages.error(request, 'برای تغییر پروفایل خود ابتدا باید وارد حساب کاربری خود شوید')
            return redirect(reverse('account:login_register_page'))
            