from django.shortcuts import render
from .models import TouristPark, TouristStation

def tourist_places(request):
    parks = TouristPark.objects.all()
    stations = TouristStation.objects.all()
    return render(request, 'tourist/places.html', {'parks': parks, 'stations': stations})

