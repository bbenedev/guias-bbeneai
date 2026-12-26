# 🎬 VIDEO — cómo armar tus reels con Claude Code + HyperFrames

HyperFrames (github.com/heygen-com/hyperframes · ⭐ 93 mil · Apache 2.0, de HeyGen) convierte HTML y animaciones en MP4. Datos verificados el 01/12/2026.

1. **Instala Node.js** 22.19 o posterior desde nodejs.org, y **FFmpeg** desde ffmpeg.org.
2. **Agrega HyperFrames a tu agente:** `npx skills add heygen-com/hyperframes`
   (o en Claude Code: `/plugin install hyperframes@claude-plugins-official`).
3. **Pídeselo en lenguaje normal:** "Hazme un reel vertical de 25 segundos sobre X, fondo negro, títulos grandes, subtítulos palabra por palabra".
4. **Revisa antes de renderizar:** `npx hyperframes preview` para verlo en el navegador.
5. **Renderiza:** `npx hyperframes render` → te deja el MP4 listo para subir.

Tips que uso:
- Voz: grábala tú o usa una voz con IA (y márcalo como contenido con IA al publicar).
- Subtítulos: whisper.cpp te da el tiempo exacto de cada palabra.
- Primer segundo: el resultado o el número más fuerte, nunca una intro.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
