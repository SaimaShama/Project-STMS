from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)
    members = models.ManyToManyField(User, related_name='teams')

    def __str__(self):
        return self.name


class Task(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('completed', 'Completed'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_tasks')  # creator
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Assigned members (can be multiple)
    assigned_to = models.ManyToManyField(User, blank=True, related_name='assigned_tasks')
    
    # Team collaboration
    team = models.ForeignKey(Team, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks')
    
     # ✅ Email reminder field
    reminder_time = models.DateTimeField(null=True, blank=True)
     # ✅ For calendar use (task creation time)
    created_at = models.DateTimeField(auto_now_add=True)
 

    def __str__(self):
        return self.title
