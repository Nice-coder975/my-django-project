from django.shortcuts import render
from .models import College, Hospital

def college_list(request):
    colleges = College.objects.all()
    hospitals = Hospital.objects.all()
    return render(request, 'college/college_list.html', {'colleges': colleges,'hospitals': hospitals })






