from rest_framework import serializers
from .models import *

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = '__all__'
        
    def get_skills(self, obj):
        # Convert "Python, Django, React" → ["Python", "Django", "React"]
        return [skill.strip() for skill in obj.skills.split(',')]