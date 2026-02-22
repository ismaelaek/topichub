from django.views import View
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib import messages
from .models import User, Topic, Category, Answer, Vote
from django.http import HttpResponseForbidden, HttpResponse

from django.contrib.auth.decorators import login_required

# Create your views here.

class Home(View):
    def get(self, request):
        topics = Topic.objects.all().order_by('-created_at')
        categories = Category.objects.all()
        return render(request, 'index.html', {'topics': topics, 'categories': categories})

    def post(self, request):
        if not request.user.is_authenticated:
            return redirect('login')
        
        title = request.POST.get('title')
        description = request.POST.get('description')
        category_id = request.POST.get('category')
        
        if title and description:
            category = None
            if category_id:
                category = Category.objects.filter(id=category_id).first()
                
            Topic.objects.create(
                user=request.user,
                title=title,
                description=description,
                category=category
            )
            messages.success(request, 'Topic published successfully!')
        else:
            messages.error(request, 'Title and description are required.')
            
        return redirect('index')

class CategoryTopics(View):
    def get(self, request, slug):
        category = get_object_or_404(Category, slug=slug)
        topics = Topic.objects.filter(category=category).order_by('-created_at')
        return render(request, 'index.html', {
            'topics': topics, 
            'selected_category': category
        })

class TopicDetail(View):
    def get(self, request, slug):
        topic = get_object_or_404(Topic, slug=slug)
        sort = request.GET.get('sort', 'newest')
        
        if sort == 'oldest':
            answers = topic.answers.all().order_by('created_at')
        else:
            answers = topic.answers.all().order_by('-created_at')
            
        return render(request, 'topic_detail.html', {
            'topic': topic,
            'answers': answers,
            'current_sort': sort
        })
    
    def post(self, request, slug):
        if not request.user.is_authenticated:
            return redirect('login')
            
        topic = get_object_or_404(Topic, slug=slug)
        content = request.POST.get('content')
        
        if content:
            Answer.objects.create(
                user=request.user,
                topic=topic,
                content=content
            )
            messages.success(request, 'Answer posted successfully!')
        else:
            messages.error(request, 'Content cannot be empty.')
            
        return redirect('topic_detail', slug=slug)

@login_required
def edit_topic(request, pk):
    topic = get_object_or_404(Topic, pk=pk)
    categories = Category.objects.all()
    if topic.user != request.user:
        return HttpResponseForbidden("You are not allowed to edit this topic.")
    
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        category_id = request.POST.get('category')
        
        if title and description:
            topic.title = title
            topic.description = description
            
            category = None
            if category_id:
                category = Category.objects.filter(id=category_id).first()
            topic.category = category
            
            topic.save()
            messages.success(request, 'Topic updated successfully!')
            return redirect('index')
        else:
            messages.error(request, 'Title and description are required.')
            
    return render(request, 'edit_topic.html', {'topic': topic, 'categories': categories})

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

@login_required
def vote(request, topic_id):
    if request.method == 'POST':
        topic = get_object_or_404(Topic, id=topic_id)
        vote_type = request.POST.get('vote_type')
        
        if vote_type in ['upvote', 'downvote']:
            existing_vote = Vote.objects.filter(user=request.user, topic=topic).first()
            
            if existing_vote:
                if existing_vote.type == vote_type:
                    existing_vote.delete()
                else:
                    existing_vote.type = vote_type
                    existing_vote.save()
            else:
                Vote.objects.create(user=request.user, topic=topic, type=vote_type)
        
        return redirect(request.META.get('HTTP_REFERER', 'index'))
    return redirect('index')

@login_required
def dashboard_redirect(request):
    if request.user.role == 'admin':
        return redirect('admin_dashboard')
    elif request.user.role == 'manager':
        return redirect('manager_dashboard')
    else:
        return redirect('index')

@login_required
def admin_dashboard(request):
    if request.user.role != 'admin':
        return HttpResponseForbidden("Access Denied")
    
    stats = {
        'topics': Topic.objects.count(),
        'users': User.objects.count(),
        'answers': Answer.objects.count(),
    }
    recent_users = User.objects.all().order_by('-date_joined')[:5]
    return render(request, 'dashboards/admin.html', {
        'stats': stats,
        'recent_users': recent_users
    })

@login_required
def manager_dashboard(request):
    if request.user.role not in ['manager', 'admin']:
        return HttpResponseForbidden("Access Denied")
    
    recent_topics = Topic.objects.all().order_by('-created_at')[:10]
    return render(request, 'dashboards/manager.html', {
        'recent_topics': recent_topics
    })