msg_file="git_msg_temp.txt"
> "$msg_file"

# On récupère :
# 1. Les fichiers modifiés (m)
# 2. Les nouveaux fichiers non-ignorés (o)
files=$(git ls-files --modified --others --exclude-standard)

if [ -z "$files" ]; then
    echo "Rien à commiter (tout est à jour ou ignoré)."
    exit
fi

for file in $files; do
    clear
    echo "--- FICHIER : $file ---"
    # Aperçu des changements (diff) ou du contenu (si nouveau)
    git diff "$file" | grep '^+' | grep -v '+++' || head -n 5 "$file"
    echo "------------------------"
    
    read -p "Commentaire pour $file : " desc
    
    if [ -n "$desc" ]; then
        echo "$desc" >> "$msg_file"
    else
        echo "Modification de $file" >> "$msg_file"
    fi
    
    git add "$file"
done

clear
echo "Message final :"
cat "$msg_file"
echo "------------------------"

git commit -F "$msg_file"
rm "$msg_file"