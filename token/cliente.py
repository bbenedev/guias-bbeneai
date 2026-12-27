"""Entra, pide el perfil, cierra sesión y vuelve a pedirlo con los mismos datos. 'leer' y 'alterar' prueban el token."""
import base64, json, sys, urllib.error, urllib.request
U = "http://127.0.0.1:8010"; T = {200: "200 entra", 401: "401 rechazado"}
def pide(r, cab={}, post=False):
    q = urllib.request.Request(U + r, headers=cab, method="POST" if post else "GET")
    try:
        with urllib.request.urlopen(q) as x: return x.status, json.load(x)
    except urllib.error.HTTPError as e: return e.code, {}
d = pide("/entrar", post=True)[1]; ses = {"X-Sesion": d["sesion"]}; jwt = lambda t: {"Authorization": "Bearer " + t}
cab, dat, fir = d["jwt"].split("."); claro = json.loads(base64.urlsafe_b64decode(dat + "=" * (-len(dat) % 4)))
modo = sys.argv[1]
if modo == "entrar": print("sesión:", d["sesion"]); print("jwt:", d["jwt"])
if modo == "leer": print("sin la clave se lee:"); print(json.dumps(claro, indent=1))
if modo == "alterar":
    claro["rol"] = "admin"; falso = base64.urlsafe_b64encode(json.dumps(claro).encode()).rstrip(b"=").decode()
    print("original:", T[pide("/perfil", jwt(d["jwt"]))[0]]); print("rol cambiado:", T[pide("/perfil", jwt(f"{cab}.{falso}.{fir}"))[0]])
if modo == "salir":
    for m in ("antes", "después"):
        print(f"{m} de salir"); print("  sesión:", T[pide("/perfil", ses)[0]]); print("  jwt:   ", T[pide("/perfil", jwt(d["jwt"]))[0]])
        pide("/salir", ses, True)
