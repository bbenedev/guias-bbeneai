cd pagina
python3 pagina.py 2>&1 | grep Error | sed 's/\. Did.*//' | fold -sw 20
true
