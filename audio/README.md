# 🎙️ AUDIO — transcribe audios gratis y sin internet con whisper.cpp

github.com/ggml-org/whisper.cpp · ⭐ 55 mil · MIT. Datos verificados el 01/12/2026.

0. **Antes:** necesitas Git, CMake, un compilador de C++ y FFmpeg.
1. **Instala:** `git clone https://github.com/ggml-org/whisper.cpp && cd whisper.cpp && cmake -B build && cmake --build build -j --config Release`
2. **Baja un modelo:** `sh ./models/download-ggml-model.sh small` (tiny 75 MiB · base 142 MiB · small 466 MiB).
3. **Convierte tu audio a WAV 16 kHz:** `ffmpeg -i reunion.m4a -ar 16000 -ac 1 reunion.wav`
4. **Transcribe en español:** `./build/bin/whisper-cli -m models/ggml-small.bin -l es -f reunion.wav -osrt`
   → te deja `reunion.wav.srt` con los tiempos de cada frase (sirve como subtítulos).

Tip: `-ml 1 -sow -oj` te da el tiempo de cada palabra en JSON (así hago los subtítulos de mis videos).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
