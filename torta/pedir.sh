curl -s -o /dev/null -w '%{http_code}\n' "localhost:8097/fotos/$1"
