from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("cours/", views.cours, name="cours"),
    path("inscription/", views.inscription, name="inscription"),
    path("connexion/", views.connexion, name="connexion")
]
