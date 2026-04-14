# Initialisation d'un fichier temporaire pour le message
msg_file=$(mktemp)
echo "RÉSUMÉ DES MODIFICATIONS :" > "$msg_file"
echo "" >> "$msg_file"

# Boucle sur chaque fichier modifié
for file in $(git diff --name-only); do
    clear
    echo "--- FICHIER : $file ---"
    git diff "$file" | grep '^+' | grep -v '+++' # Affiche juste les ajouts pour aller vite
    echo "------------------------"
    read -p "Qu'as-tu changé dans $file ? " desc
    
    if [ -z "$desc" ]; then desc="Modification mineure"; fi
    
    # On ajoute la ligne au fichier temporaire et on 'stage' le fichier
    echo "- $file : $desc" >> "$msg_file"
    git add "$file"
done

# On termine par un seul gros commit avec le message construit
clear
echo "Validation du gros commit..."
git commit -F "$msg_file"

# Nettoyage
rm "$msg_file"
echo "Terminé ! Ton commit contient le détail par fichier."