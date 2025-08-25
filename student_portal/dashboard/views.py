

# Create your views here.
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect

@login_required
def dashboard(request):
    # Example: fetch attendance & grades for the logged-in student
    attendance = 92  # placeholder
    grades = {"Math": "A", "Science": "B+"}  # placeholder
    return render(request, "dashboard.html", {"attendance": attendance, "grades": grades})



def home(request):
    return render(request, "home.html")

