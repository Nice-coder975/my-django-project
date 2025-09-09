from django.shortcuts import render
from .models import Hotel, Mall

def places_list(request):
    hotels = Hotel.objects.all()
    malls = Mall.objects.all()
    return render(request, 'places/places_list.html', {'hotels': hotels, 'malls': malls})

