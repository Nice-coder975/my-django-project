from django.shortcuts import render
from transport.models import Station, TransportMode


def transport_section(request):
    plane = TransportMode.objects.get(name="Plane")
    metro = TransportMode.objects.get(name="Metro")
    train = TransportMode.objects.get(name="Train")


    
    plane_stations = Station.objects.filter(transport_mode=plane)
    metro_stations = Station.objects.filter(transport_mode=metro)
    train_stations = Station.objects.filter(transport_mode=train)


    context = {
        'plane_stations': Station.objects.filter(transport_mode=plane),
        'metro_stations': Station.objects.filter(transport_mode=metro),
        'train_stations': Station.objects.filter(transport_mode=train),
    }
    return render(request, 'transport/transport_section.html', context)
