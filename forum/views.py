from django.views import View
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib import messages
from .models import User, Topic
from django.http import HttpResponseForbidden

from django.contrib.auth.decorators import login_required

# Create your views here.

class Home(View):
    def get(self, request):
        topics = Topic.objects.all().order_by('-created_at')
        return render(request, 'index.html', {'topics': topics})

    def post(self, request):
        if not request.user.is_authenticated:
            return redirect('login')
        
        title = request.POST.get('title')
        description = request.POST.get('description')
        
        if title and description:
            Topic.objects.create(
                user=request.user,
                title=title,
                description=description
            )
            messages.success(request, 'Topic published successfully!')
        else:
            messages.error(request, 'Title and description are required.')
            
        return redirect('index')

@login_required
def edit_topic(request, pk):
    topic = get_object_or_404(Topic, pk=pk)
    if topic.user != request.user:
        return HttpResponseForbidden("You are not allowed to edit this topic.")
    
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        if title and description:
            topic.title = title
            topic.description = description
            topic.save()
            messages.success(request, 'Topic updated successfully!')
            return redirect('index')
        else:
            messages.error(request, 'Title and description are required.')
            
    return render(request, 'edit_topic.html', {'topic': topic})

@login_required
def delete_topic(request, pk):
    topic = get_object_or_404(Topic, pk=pk)
    if topic.user != request.user:
        return HttpResponseForbidden("You are not allowed to delete this topic.")
    
    topic.delete()
    messages.success(request, 'Topic deleted successfully!')
    return redirect(request.META.get('HTTP_REFERER', 'index'))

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