# EQUIPO — Claude ordena, un modelo gratis trabaja

Funciona en Linux y Mac. En Windows, dentro de WSL2. Necesitas Git, Node.js 22, `tmux`, Docker con `docker compose`, Claude Code con tu cuenta y una cuenta gratis de OpenRouter.

## 1. Agent of Empires: conecta a los dos
```bash
curl -fsSL https://raw.githubusercontent.com/agent-of-empires/agent-of-empires/main/scripts/install.sh | bash
aoe --version
```
Lee cualquier instalador antes de correrlo. También sirve `brew install aoe`.

## 2. opencode: donde corre el modelo gratis
```bash
npm install -g opencode-ai
opencode --version
```
Probé la versión 1.19.6. La página ya muestra la 2, que se configura distinto: usa la pestaña V1 (opencode.ai/v1/docs).

## 3. La clave gratis de OpenRouter
1. Crea la clave en openrouter.ai/keys.
2. Corre `opencode auth login`, elige OpenRouter y pega la clave ahí. No la escribas en un archivo ni la muestres en un video.
3. Mira los modelos gratis: `opencode models | grep ':free'`.

## 4. Firecrawl en tu computadora
Son los pasos de su guía oficial (docs.firecrawl.dev/contributing/self-host). No pide clave.
```bash
git clone https://github.com/firecrawl/firecrawl.git
cd firecrawl
git checkout v2.11.162
cat > .env <<'EOF'
USE_DB_AUTHENTICATION=false
POSTGRES_USER=postgres
POSTGRES_PASSWORD=cambia-esto-por-una-clave-larga
POSTGRES_DB=postgres
PORT=127.0.0.1:3002
EOF
docker compose up --build -d
curl -s localhost:3002/health/readiness
```
La línea `PORT=127.0.0.1:3002` es mía: hace que solo tu computadora pueda usarlo, porque así no tiene contraseña. No lo abras a internet.

Yo no usé `docker compose`: levanté las imágenes ya armadas de Firecrawl con Podman. Ocupan unos 3 GB. Si tu computadora no puede, usa la versión en la nube con una clave gratis: cambia `FIRECRAWL_API_URL` por `FIRECRAWL_API_KEY`.

Para apagarlo: `docker compose down`.

## 5. Crea una carpeta con estos archivos
Sal de `firecrawl` primero: `cd .. && mkdir equipo && cd equipo`.
`opencode.json`
```json
{
  "mcp": {
    "playwright": {
      "type": "local",
      "command": ["npx", "-y",
        "@playwright/mcp@latest",
        "--headless", "--isolated"]
    },
    "firecrawl": {
      "type": "local",
      "command": ["npx", "-y",
        "firecrawl-mcp@latest"],
      "environment": {
        "FIRECRAWL_API_URL":
          "http://localhost:3002"
      }
    }
  },
  "permission": {
    "bash": "deny",
    "webfetch": "deny"
  }
}
```

`AGENTS.md`
```markdown
Eres el trabajador.
Para leer una página, usa firecrawl_scrape una sola vez.
Si hay que hacer clic o escribir, usa playwright.
Guarda el archivo con la herramienta write, en esta carpeta.
No instales nada y no escribas programas. No inventes datos.
```

`mandar.sh`
```bash
#!/bin/bash
# Le da una tarea al trabajador y espera a que termine
aoe -p demo send worker "$1"
aoe -p demo session wait worker --until running --timeout 20000
aoe -p demo session wait worker --until idle --until waiting --timeout 240000
```

`jefe.md`
```markdown
Tú diriges. No navegues ni extraigas datos.
1. Da la tarea: bash mandar.sh "tarea"
2. Lee viajes.csv y revísalo.
3. Si algo falta, pide corregirlo una vez.
Tarea: con Firecrawl, leer
https://books.toscrape.com/catalogue/category/books/travel_2/index.html
y guardar en viajes.csv todos los libros,
con las columnas titulo,precio.
Al final responde en una sola línea.
```

`jefe.sh`
```bash
#!/bin/bash
# Claude Opus da la orden y revisa. Solo puede usar mandar.sh y leer.
claude -p "$(cat jefe.md)" --model opus --setting-sources project --strict-mcp-config \
  --allowedTools "Bash(bash mandar.sh:*)" "Read" "$@" < /dev/null
```

`lista.sh`
```bash
# Muestra los primeros libros y sus precios
tr -d '"' < viajes.csv | awk -F, 'NR>1{print substr($1,1,17), $NF}' | head -6
```

`opencode.json` conecta Playwright y Firecrawl, y le quita la terminal al trabajador. En mi primera prueba quiso instalar paquetes por su cuenta.

Comprueba que las dos estén conectadas:
```bash
opencode mcp list
```
Si falta el navegador de Playwright: `npx playwright install chromium`.

## 6. Arranca
```bash
aoe profile create demo
aoe -p demo add . -t worker -c opencode --extra-args "-m openrouter/nvidia/nemotron-3.5-lightning:free" -l
bash jefe.sh
bash lista.sh
grep -c £ viajes.csv
```
Para ver al trabajador en vivo: `aoe -p demo`. Para terminar: `aoe -p demo session stop worker`.

## Qué pasó en mi prueba
El equipo, con Playwright (24/12/2026): 11 de 11 libros en 180 segundos, y Claude escribió 630 tokens. Claude sin ayuda, también con Playwright: 11 de 11 en 13 segundos y 1061 tokens. Es una sola vuelta de cada uno. Otra vuelta del equipo falló porque se terminó el cupo gratis.

Con Firecrawl probé que lee la tienda y que Claude sin ayuda saca los 11 libros en 11 segundos. El equipo con Firecrawl, el mismo día: 11 de 11 en 56 segundos, y Claude escribió 444 tokens. Comparé los títulos y precios con la página y coinciden. También es una sola vuelta de cada uno.

## Los límites
- Gratis son 20 pedidos por minuto y 50 por día. Con 10 créditos comprados, 1000 por día. Cada paso del trabajador cuenta como un pedido.
- Un modelo gratis puede estar saturado. Cambia de modelo o espera.
- No le mandes claves ni datos de otras personas.
- En tareas cortas conviene Claude solo.

## Antes de copiar datos de una página
Usa sitios de práctica como books.toscrape.com para aprender. En los demás, lee las condiciones y el archivo robots.txt, y no juntes datos personales.

Fuentes: github.com/agent-of-empires/agent-of-empires, opencode.ai/v1/docs, openrouter.ai/docs, docs.firecrawl.dev y github.com/microsoft/playwright-mcp.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
