from django.shortcuts import render
from .models import File

# Create your views here.
def home(request):
    files = File.objects.all()
    return render(request, "index.html", {"files": files})
    




