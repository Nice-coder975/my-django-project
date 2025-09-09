from django.urls import path
from . import views

urlpatterns = [
       path('', views.places_list, name='places_list'),
      
]
