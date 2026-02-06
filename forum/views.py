from django.views import View
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from .models import User, Topic

from django.contrib.auth.decorators import login_required

# Create your views here.

class Home(View):
    def get(self, request):
        topics = Topic.objects.all()
        return render(request, 'index.html', {'topics': topics})

@login_required
def profile(request):
    topics = Topic.objects.filter(user=request.user)
    return render(request, 'profile.html', {'topics': topics})

@login_required
def edit_profile(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name', '')
        user.last_name = request.POST.get('last_name', '')
        user.bio = request.POST.get('bio', '')
        
        if 'avatar' in request.FILES:
            user.avatar = request.FILES['avatar']
            
        user.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
        
    return render(request, 'editProfile.html')

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('register')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')
            
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.is_staff = False
        user.is_superuser = False
        user.save()
        
        login(request, user)
        return redirect('index')

    return render(request, 'register.html')