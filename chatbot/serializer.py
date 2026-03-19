from rest_framework import serializers
from .models import Conversation, Message, UserProfile, JobSearchHistory

class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['id', 'content', 'is_bot', 'timestamp', 'intent', 'entities']

class ConversationSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True)
    
    class Meta:
        model = Conversation
        fields = ['id', 'session_id', 'created_at', 'updated_at', 'messages']

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['session_id', 'skills', 'interests', 'preferred_locations', 'experience_level']

class JobSearchHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = JobSearchHistory
        fields = ['session_id', 'query', 'results_count', 'timestamp']

class ChatMessageSerializer(serializers.Serializer):
    message = serializers.CharField(max_length=1000)
    session_id = serializers.CharField(max_length=255, required=False)

class ChatResponseSerializer(serializers.Serializer):
    response = serializers.CharField()
    intent = serializers.CharField()
    confidence = serializers.FloatField()
    entities = serializers.JSONField()
    jobs = serializers.JSONField(required=False)
    session_id = serializers.CharField(required=False)