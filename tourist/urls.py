from django.urls import path
from . import views

urlpatterns = [
    path('', views.tourist_places, name='tourist_places'),
    
]
