from django.db import models

# Create your models here.
class Candidate(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    location = models.CharField(max_length=100) 
    experience_level = models.IntegerField()
    skills = models.TextField()
    match_score = models.FloatField()
    avatar = models.CharField(max_length=4, blank=True, help_text="Initials or short identifier")

    def __str__(self):
        return self.name