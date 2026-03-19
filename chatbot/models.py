from django.db import models
import uuid

class Conversation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    session_id = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Message(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    content = models.TextField()
    is_bot = models.BooleanField(default=False)
    timestamp = models.DateTimeField(auto_now_add=True)
    intent = models.CharField(max_length=100, blank=True, null=True)
    entities = models.JSONField(default=dict, blank=True)

class UserProfile(models.Model):
    session_id = models.CharField(max_length=255, unique=True)
    skills = models.JSONField(default=list, blank=True)
    interests = models.JSONField(default=list, blank=True)
    preferred_locations = models.JSONField(default=list, blank=True)
    experience_level = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class JobSearchHistory(models.Model):
    session_id = models.CharField(max_length=255)
    query = models.JSONField(default=dict)
    results_count = models.IntegerField(default=0)
    timestamp = models.DateTimeField(auto_now_add=True)