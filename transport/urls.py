from django.urls import path
from . import views

urlpatterns = [
    path('', views.transport_section, name='transport_section'),
]
