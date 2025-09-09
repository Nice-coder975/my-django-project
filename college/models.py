from django.db import models

class College(models.Model):
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    type = models.CharField(max_length=50)
    image = models.ImageField(upload_to='colleges/', null=True, blank=True)

    def __str__(self):
        return self.name
    
class Hospital(models.Model):
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    type = models.CharField(max_length=100)
    image = models.ImageField(upload_to='hospital_images/', blank=True, null=True)

    def __str__(self):
        return self.name