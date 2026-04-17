#!/bin/sh

# On attend quelques secondes pour être sûr que MariaDB a fini son setup interne
echo "Attente de la base de données..."
sleep 5

# Appliquer les migrations
echo "Application des migrations..."
python manage.py migrate --noinput

# Créer un superuser automatiquement (si il n'existe pas déjà)
# On utilise une variable d'environnement pour le mot de passe
echo "Création du superuser..."
python manage.py shell <<EOF
from django.contrib.auth import get_user_model;
User = get_user_model();
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser créé avec succès !')
else:
    print('Superuser existe déjà.')
EOF

# Lancer le serveur Django
echo "Lancement du serveur..."
exec python manage.py runserver 0.0.0.0:8000