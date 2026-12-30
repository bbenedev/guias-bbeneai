cd pagina
exec 3>&1 > ../pasos.txt 2>&1
git bisect start HEAD HEAD~99
git bisect run python3 pagina.py
git show -s --format='Culpable: %s' refs/bisect/bad >&3
