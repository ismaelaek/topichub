from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class User(AbstractUser):
    bio = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    enabled = models.BooleanField(default=True)

    class Meta:
        pass

    def __str__(self):
        return self.username

class Topic(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='topics')
    title = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Answer(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='answers')
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='answers')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.content

class Vote(models.Model):
    VOTE_TYPE = [
        ('upvote', 'Upvote'),
        ('downvote', 'Downvote')
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='votes')
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='votes')
    type = models.CharField(max_length=10, choices=VOTE_TYPE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.type
    
    class Meta:
        unique_together = ('user', 'topic')

    