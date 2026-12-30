# rsync copia solo lo que falta
rsync -av fotos/ disco/ | grep -c jpg
