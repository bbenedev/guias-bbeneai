"""Busca pistas en el código guardado de una web. No se conecta a internet: solo lee archivos."""
import json
import re
import sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit("Uso: python3 pistas.py CARPETA")
CARPETA = Path(sys.argv[1])
textos = {f.name: f.read_text(errors="ignore") for f in CARPETA.rglob("*")
          if f.is_file() and f.suffix not in {".png", ".json"}}
todo = "\n".join(textos.values()).replace('\\"', '"')

def contar(patron):
    return len(re.findall(patron, todo))

# 1. Las respuestas al retiro que ya vienen escritas
respuestas = {}
for clave in ("Success", "Verification", "Pending", "Error", "Wager"):
    m = re.search(rf'"result{clave}Text":"(.*?)"', todo)
    if m:
        respuestas[clave] = re.sub(r"\\u003c.*?\\u003e", "", m.group(1))

# 2. Cómo llaman a cada lado del chat
jerga = {"mammoth": contar(r"\bmammoth\b"), "worker": contar(r'"worker"')}

# 3. La letra rusa que quedó en medio del español
rusas = sorted(set(re.findall(r"[a-záéíóúñ]+ и [a-záéíóúñ]+", todo)))

# 4. Juegos servidos desde el propio dominio
juegos = {p: len(set(re.findall(rf"/api/slots/{p}/([\w-]+)", todo))) for p in ("pragmatic", "hacksaw")}

r = {"archivos": len(textos), "respuestas_retiro": respuestas, "jerga": jerga,
     "letra_rusa": rusas, "juegos": juegos,
     "cobro_por_afiliado": contar("postback-attribution")}
Path("pistas.json").write_text(json.dumps(r, ensure_ascii=False, indent=2))

print(f"Archivos leídos: {len(textos)}\n\nRespuestas al retiro, ya escritas:")
for k, v in respuestas.items():
    print(f"  {k:13}{v}")
print("\nNombres en el chat:", jerga, "\nLetra rusa:", rusas, "\nJuegos en su propio servidor:", juegos)
