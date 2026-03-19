from django.db import models

# Create your models here.
class Signup(models.Model):
    full_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    
    def __str__(self):
        return self.full_name