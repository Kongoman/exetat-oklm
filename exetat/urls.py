from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("cours/", views.cours, name="cours"),
    path("inscription/", views.inscription, name="inscription"),
    path('cours/<slug:slug>/', views.course_detail, name="cours_detail"),
    path("connexion/", views.connexion, name="connexion"),
    path("logout/", views.logout_user, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("profile/edit/", views.profile_edit, name="profile_edit"),
]
