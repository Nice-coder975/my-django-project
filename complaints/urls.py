from django.urls import path
from . import views

urlpatterns = [
    path('', views.complaint_list, name='complaint_list'),
    path('new/', views.complaint_create, name='complaint_create'),
    path('<int:pk>/edit/', views.complaint_update, name='complaint_update'),
    path('<int:pk>/delete/', views.complaint_delete, name='complaint_delete'),
    path('tourist-places/', views.tourist_places, name='tourist_places'), 
]
