from django.urls import path
from django.contrib.auth import views as auth_views
from .views import register, profile, edit_profile, edit_topic, delete_topic, Home

urlpatterns = [
    path('', Home.as_view(), name='index'),
    path('profile/', profile, name='profile'),
    path('profile/edit/', edit_profile, name='edit_profile'),
    path('topic/edit/<int:pk>/', edit_topic, name='edit_topic'),
    path('topic/delete/<int:pk>/', delete_topic, name='delete_topic'),
    path('register/', register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
]