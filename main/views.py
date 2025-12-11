from django.shortcuts import render
from .models import Settings

def index(request):
    setting = Settings.objects.first()
    return render(request, 'index.html', {'setting': setting})