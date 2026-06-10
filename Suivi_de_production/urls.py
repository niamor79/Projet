from django.urls import path
from . import views

urlpatterns = [
    path('fiche_controle_reception/', views.ct, name='fiche_controle_reception'),
]
