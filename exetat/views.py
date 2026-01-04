from django.shortcuts import render

def home(request):
    return render(request, 'pages/home.html')

def cours(request):
    return render(request, 'pages/cours.html')


def inscription(request):
    return render(request, 'pages/inscription.html')

def connexion(request):
    return render(request, 'pages/connexion.html')
