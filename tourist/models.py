from django.db import models

class TouristPark(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=300)
    fare = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='park_images/')

    def __str__(self):
        return self.name


class TouristStation(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=300)
    image = models.ImageField(upload_to='station_images/')

    def __str__(self):
        return self.name
