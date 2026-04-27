# Global
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.core.mail import send_mail

# Local
from .models import *
from .forms import *



def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            subject = 'Регистрация успешно пройдена'
            message = f'Привет {user.username}'
            to_email = user.email
            send_mail(
                subject=subject,
                message=message,
                from_email=None,
                recipient_list=[to_email]
            )
            login(request, user)
            return redirect('shop:get_all_products')
    else:
        form = SignUpForm()
    
    return render(request, 'signup.html', {'form': form})


def get_all_user(request):
    all_users = CustomerUser.objects.all()
    return render(request, 'all_users.html', {'all_users': all_users})



def signin(request):
    if request.method == 'POST':
        form = SignInForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username', '').strip()
            password = form.cleaned_data.get('password', '').strip()
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('shop:get_all_products')
        else:
            error_message = 'неверный логин или пароль'
            return render (request, 'signin.html', {'form': form, 'error_message':error_message})



    else:
        form = SignInForm()
    return render(request, 'signin.html', {'form': form})

def signout(request):
    logout(request)
    return redirect('users:signin')



###########################################################


# def signup(request):
#     if request.method == 'POST':
#         form = SignUpForm(request.POST, request.FILES)
#         if form.is_valid():
#             username = form.cleaned_data['username']
#             password = form.cleaned_data.get('password')
#             email = form.cleaned_data.get('email')
#             photo = form.cleaned_data.get('photo')
#             phone_number = form.cleaned_data.get('phone_number')
#             role = form.cleaned_data.get('role')

#             user = CustomerUser.objects.create_user(
#                username=username,
#                password=password,
#                email=email
#             )

#             user.photo=photo
#             user.phone_number=phone_number
#             user.role=role
#             user.save()
            

#             return redirect('users:get_all_user')
#     else:
#         form = SignUpForm()
    
#     return render(request, 'signup.html', {'form': form})



