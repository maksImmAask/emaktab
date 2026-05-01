from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages

from main.models import Student, Teacher

from .forms import RegisterForm
from .models import Profile

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            profile, _ = Profile.objects.get_or_create(user=user)
            profile.role = form.cleaned_data['role']
            profile.save()

            role = profile.role

            if role == 'student':
                Student.objects.create(
                    user=user,
                    school_class=form.cleaned_data['school_class']
                )
            else:
                Teacher.objects.create(user=user)
            
            messages.success(request, 'Аккаунт создан!')
            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)

            profile, _ = Profile.objects.get_or_create(user=user)
            role = profile.role

            return redirect('main')
        else:
            messages.error(request, 'Неверный логин или пароль')

    return render(request, 'accounts/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')