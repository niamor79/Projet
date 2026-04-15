from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.models import User, Group
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required

@login_required  # Si l'utilisateur n'est pas logué, Django le renvoie au login
def dashboard(request):
    return render(request, 'dashboard.html')

@login_required
def profil(request):
    return render(request, 'profil.html') # Assure-toi que le nom du fichier correspond

@staff_member_required
def admin_users(request):
    if request.method == "POST":
        action = request.POST.get('action')
        
        if action == 'create':
            un = request.POST.get('username')
            pw = request.POST.get('password')
            fn = request.POST.get('firstname') # Nouveau
            ln = request.POST.get('lastname')  # Nouveau
            is_admin = request.POST.get('is_admin') == 'on'
            #is_delivery = request.POST.get('is_delivery') == 'on'

            # Création propre
            user = User.objects.create_user(username=un, password=pw, first_name=fn, last_name=ln)
            user.is_staff = is_admin
            user.save()


            #if is_delivery:
            #    group, _ = Group.objects.get_or_create(name='Livreur')
            #    user.groups.add(group)
            
            return redirect('admin_users')

        elif action == 'delete':
            user_id = request.POST.get('user_id')
            user_to_delete = get_object_or_404(User, id=user_id)
            if not user_to_delete.is_superuser:
                user_to_delete.delete()
            return redirect('admin_users')

    users = User.objects.all().prefetch_related('groups')
    return render(request, 'admin_users.html', {'users': users})