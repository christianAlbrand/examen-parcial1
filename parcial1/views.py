from django.shortcuts import render

def home(request):
    return render(request, 'parcial1/home.html')

def about(request):
    return render(request, 'parcial1/about.html')