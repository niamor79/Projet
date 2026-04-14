from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required  # Si l'utilisateur n'est pas logué, Django le renvoie au login
def dashboard(request):
    return render(request, 'dashboard.html')