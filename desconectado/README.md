# DESCONECTADO — una IA en tu computadora, sin internet

El modelo queda guardado en tu disco. Después de bajarlo una vez, responde aunque cortes la red.

## Instalación (una vez, con internet)

1. Instala Ollama desde `https://ollama.com/download` (Windows, Mac o Linux).
2. Baja un modelo. Pesa varios GB:

```bash
ollama pull qwen3:8b
```

Si tu computadora tiene poca memoria, prueba uno más chico: `ollama pull qwen3:1.7b`

## Úsalo

```bash
ollama run qwen3:8b "Explícame qué es el phishing en una frase"
```

## Comprueba que no usa internet

Apaga el WiFi y repite la pregunta. En Linux con NetworkManager también puedes hacer:

```bash
nmcli networking off
ollama run qwen3:8b "Hola"
nmcli networking on
```

## Límites

- No conoce noticias posteriores a su entrenamiento.
- Un modelo de 8B necesita unos 8 GB de memoria libre. Los más chicos se equivocan más.
- Ollama también ofrece modelos en la nube, con `cloud` en el nombre. Esos sí envían tu texto a un servidor.
- Inventa datos con seguridad. Verifica lo importante.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
