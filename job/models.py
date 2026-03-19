from django.db import models

# Create your models here.
class Job(models.Model):
    CATEGORY_CHOICES = [
        ('all', 'All'),
        ('remote', 'Remote'),
        ('hybrid', 'Hybrid'),
    ]

    role = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    work_time = models.CharField(max_length=50)
    salary = models.CharField(max_length=50)
    skills = models.TextField()
    date = models.DateField(auto_now_add=True)
    match_score = models.FloatField()
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default='all')
    
    def __str__(self):
        return self.role