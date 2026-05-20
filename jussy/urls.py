from django.urls import path
from . import views

urlpatterns = [
    path('formulaire/', views.ct, name='formulaire'),
]
