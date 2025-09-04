from django.shortcuts import render
from django.shortcuts import render
from .models import StudentProfile

def home(request):
    students = StudentProfile.objects.select_related("user").all()
    return render(request, "home.html", {"students": students})
