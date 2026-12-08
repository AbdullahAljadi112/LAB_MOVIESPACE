from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout


def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, 'All fields are required.')

        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')

        else:
            User.objects.create_user(
                username=username,
                password=password
            )
            messages.success(request, 'Account created successfully!')
            return redirect('accounts:signin')

    return render(request, 'accounts/signup.html')


def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, 'Signed in successfully!')
            return redirect('main:home')

        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/signin.html')
def signout(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'Signed out successfully!')

    return redirect('main:home')