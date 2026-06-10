from django.shortcuts import render, redirect
from .forms import ctForm

def ct(request):
    if request.method == 'POST':
        form = ctForm(request.POST)
        if form.is_valid():
            form.save()
            form = ctForm()
    else:
        form = ctForm()

    return render(request, 'fiche_controle_reception.html', {'form': form})