# On récupère les fichiers modifiés et nouveaux (respecte le .gitignore)
files=$(git ls-files --modified --others --exclude-standard)

if [ -z "$files" ]; then
    echo "Rien à commiter."
    exit 0
fi

for file in $files; do
    clear
    echo "--- FICHIER : $file ---"
    # Aperçu rapide des changements
    git diff "$file" 2>/dev/null | grep '^+' | grep -v '+++' || head -n 5 "$file"
    echo "------------------------"
    
    read -p "Message pour ce commit ($file) : " msg
    
    if [ -n "$msg" ]; then
        git add "$file"
        git commit -m "$msg"
    else
        echo "Saut de $file (pas de message saisi)."
    fi
done

echo "✅ Tous les fichiers ont été commités individuellement !"