from pathlib import Path
from urllib.parse import urlparse
import os
import shutil
import tempfile

from flask import Flask, jsonify, render_template, request, send_file
import yt_dlp
from yt_dlp.utils import DownloadError

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


def is_supported_youtube_url(value: str) -> bool:
    try:
        parsed = urlparse(value.strip())
        host = (parsed.hostname or "").lower()
        allowed = (
            host == "youtu.be"
            or host == "youtube.com"
            or host.endswith(".youtube.com")
        )
        return parsed.scheme in {"http", "https"} and allowed
    except ValueError:
        return False


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/api/download")
def download_audio():
    data = request.get_json(silent=True) or {}
    url = str(data.get("url", "")).strip()
    confirmed = data.get("authorized") is True

    if not confirmed:
        return jsonify(error="Confirmá que tenés derecho o permiso para descargar este contenido."), 400

    if not is_supported_youtube_url(url):
        return jsonify(error="Pegá un enlace válido de YouTube."), 400

    work_dir = Path(tempfile.mkdtemp(prefix="youtube-audio-"))
    ffmpeg_location = os.environ.get("FFMPEG_LOCATION")

    options = {
        "format": "bestaudio/best",
        "outtmpl": str(work_dir / "%(title).180B [%(id)s].%(ext)s"),
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "restrictfilenames": True,
        "max_filesize": 100 * 1024 * 1024,
        "match_filter": yt_dlp.utils.match_filter_func("duration <= 7200"),
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }

    if ffmpeg_location:
        options["ffmpeg_location"] = ffmpeg_location

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=True)

        audio_files = list(work_dir.glob("*.mp3"))
        if not audio_files:
            raise RuntimeError("No se encontró el MP3 generado. Revisá que FFmpeg esté instalado.")

        audio_path = audio_files[0]
        response = send_file(
            audio_path,
            as_attachment=True,
            download_name=audio_path.name,
            mimetype="audio/mpeg",
        )
        response.call_on_close(lambda: shutil.rmtree(work_dir, ignore_errors=True))
        return response

    except DownloadError:
        shutil.rmtree(work_dir, ignore_errors=True)
        return jsonify(error="No se pudo procesar el enlace. Puede que el video no esté disponible o que yt-dlp necesite actualizarse."), 400
    except Exception as exc:
        shutil.rmtree(work_dir, ignore_errors=True)
        app.logger.exception("Error al convertir audio")
        return jsonify(error=str(exc) or "Ocurrió un error inesperado."), 500


if __name__ == "__main__":
    # Solo escucha en esta computadora; no expone el descargador a Internet.
    app.run(host="127.0.0.1", port=5000, debug=False)
