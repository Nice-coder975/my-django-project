from django.db import models

class TransportMode(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Station(models.Model):
    transport_mode = models.ForeignKey(TransportMode, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    code = models.CharField(max_length=10, blank=True, null=True)
    image = models.ImageField(upload_to='station_images/', blank=True, null=True)

    def __str__(self):
        return self.name
