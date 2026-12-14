# YouTube Audio Downloader

Aplicación local para convertir a MP3 contenido propio o contenido para el que tengas autorización de descarga.

## Cómo usar en Windows

1. Instala Python 3.11 o superior.
2. Instala FFmpeg y asegúrate de que esté disponible en el PATH. Si lo tienes en otra carpeta, configura la variable `FFMPEG_LOCATION` en `start.bat`.
3. Descarga este repositorio o clónalo:
   `git clone https://github.com/tonga32/youtube-audio-downloader.git`
4. Ejecuta `start.bat`.
5. La primera ejecución instala las dependencias automáticamente.
6. Se abrirá el navegador en `http://127.0.0.1:5000`.

La aplicación escucha únicamente en `127.0.0.1`: no es un servicio público y no debe exponerse directamente a Internet.

## Tecnologías

- Python + Flask
- yt-dlp
- FFmpeg

## Notas

- Procesa un video por vez; no descarga listas de reproducción.
- Convierte el audio a MP3 a 192 kbps.
- Se limita la duración a dos horas y el tamaño de origen a 100 MB.
- Para contenido propio o autorizado. Respetá los derechos de autor y las condiciones aplicables de la plataforma.
