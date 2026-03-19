from rest_framework import serializers
from .models import *

class CandidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = '__all__'
        
    def get_skills(self, obj):
        # Convert "Python, Django, React" → ["Python", "Django", "React"]
        return [skill.strip() for skill in obj.skills.split(',')]