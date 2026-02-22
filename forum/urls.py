from django.urls import path
from django.contrib.auth import views as auth_views
from .views import register, profile, edit_profile, edit_topic, delete_topic, Home, CategoryTopics, TopicDetail, vote, dashboard_redirect, admin_dashboard, manager_dashboard

urlpatterns = [
    path('', Home.as_view(), name='index'),
    path('dashboard/', dashboard_redirect, name='dashboard_redirect'),
    path('dashboard/admin/', admin_dashboard, name='admin_dashboard'),
    path('dashboard/manager/', manager_dashboard, name='manager_dashboard'),
    path('profile/', profile, name='profile'),
    path('profile/edit/', edit_profile, name='edit_profile'),
    path('topic/<slug:slug>/', TopicDetail.as_view(), name='topic_detail'),
    path('topic/vote/<int:topic_id>/', vote, name='vote'),
    path('topic/edit/<int:pk>/', edit_topic, name='edit_topic'),
    path('topic/delete/<int:pk>/', delete_topic, name='delete_topic'),
    path('register/', register, name='register'),
    path('category/<slug:slug>/', CategoryTopics.as_view(), name='category_topics'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
]