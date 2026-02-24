from django.shortcuts import render
from .models import New
# Create your views here.
def home(request):
    information = New.objects.all()
    context = {
        'jobs': information
    }
    return render(request, 'home.html', context)



