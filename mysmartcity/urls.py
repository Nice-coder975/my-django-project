"""
URL configuration for mysmartcity project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path , include
# from complaints.views import home
from django.conf import settings
from django.conf.urls.static import static

from places import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),  
    path('complaints/', include('complaints.urls')),
    path('tourist/', include('tourist.urls')),
    path('transport/', include('transport.urls')),
    path('places/', include('places.urls')),  
    path('about/', include('about.urls')), 
    path('colleges/', include('college.urls')), 
    # path('', views.complaint_list,name='complaint_list'),
    # path('new/', views.complaint_create, name='complaint_create'),
    # path('<int:pk>/edit/', views.complaint_update, name='complaint_update'),
    # path('<int:pk>/delete/', views.complaint_delete, name='complaint_delete'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
