from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .form import SignUpForm, ProfileForm
from .models import Course
from .models import Subject


def cours(request):
    cours = Course.objects.all()
    return render(request, 'pages/cours.html', context={'cours' : cours})


def course_detail(request, slug):
    cours = get_object_or_404(Course, slug=slug)
    return render(request, 'pages/cours_detaiils.html', {'cours': cours})



def inscription(request):
	if request.method == 'POST':
		form = SignUpForm(request.POST)
		if form.is_valid():
			form.save()
			username = form.cleaned_data.get('username')
			password = form.cleaned_data.get('password1')
			user = authenticate(request, username=username, password=password)
			if user is not None:
				login(request, user)
			messages.success(request, "Inscription réussie ! Bienvenue.")
			return redirect('home')
	else:
		form = SignUpForm()

	return render(request, 'pages/inscription.html', {'form': form})

def connexion(request):
	if request.method == 'POST':
		username = request.POST.get('username')
		password = request.POST.get('password')
		user = authenticate(request, username=username, password=password)
		if user is not None:
			login(request, user)
			messages.success(request, "Vous êtes connecté.")
			return redirect('home')
		else:
			messages.error(request, "Nom d'utilisateur ou mot de passe invalide.")
			return redirect('connexion')

	return render(request, 'pages/connexion.html')





def home(request):
	return render(request, 'pages/home.html')



def logout_user(request):
	logout(request)
	messages.success(request, "You Have Been Logged Out...")
	return redirect('home')


def register_user(request):
	if request.method == 'POST':
		form = SignUpForm(request.POST)
		if form.is_valid():
			form.save()
			# Authenticate and login
			username = form.cleaned_data['username']
			password = form.cleaned_data['password1']
			user = authenticate(username=username, password=password)
			login(request, user)
			messages.success(request, "You Have Successfully Registered! Welcome!")
			return redirect('connexion')
	else:
		form = SignUpForm()
		return render(request, 'pages/inscription.html', {'form':form})

	return render(request, 'pages/inscription.html', {'form':form})


@login_required
def dashboard(request):
	# basic dashboard with profile summary and links
	return render(request, 'pages/dashboard.html')


@login_required
def profile_edit(request):
	if request.method == 'POST':
		form = ProfileForm(request.POST, instance=request.user)
		if form.is_valid():
			form.save()
			messages.success(request, 'Profil mis à jour.')
			return redirect('dashboard')
	else:
		form = ProfileForm(instance=request.user)
	return render(request, 'pages/profile_edit.html', {'form': form})