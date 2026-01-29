from django.shortcuts import render
from .models import *

# Create your views here.
def home(request):
  category = Category.objects.filter(status=0)
  return render(request, 'home/home.html', {"category":category})

