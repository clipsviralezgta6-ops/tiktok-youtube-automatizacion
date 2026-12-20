
import os
import json
from yt_dlp import YoutubeDL

CUENTA = "https://www.tiktok.com/@danirepclips"
ARCHIVO_ESTADO = "videos/publicados.json"
ARCHIVO_NUEVO = "videos/nuevo_video.txt"

os.makedirs("videos", exist_ok=True)

if os.path.exists(ARCHIVO_ESTADO):
    with open(ARCHIVO_ESTADO, "r") as f:
        publicados = json.load(f)
else:
    publicados = []

opciones = {
    "quiet": False,
    "no_warnings": True,
    "extract_flat": True,
    "playlistend": 100,
}

try:
    with YoutubeDL(opciones) as yt:
        print("Revisando el historial de TikTok...")
        info = yt.extract_info(CUENTA, download=False)
        entradas = info.get("entries") or []

        pendientes = [
            v for v in entradas
            if v and v.get("id") and v["id"] not in publicados
        ]

        if not pendientes:
            print("No hay vídeos pendientes.")
            raise SystemExit(0)

        video = pendientes[-1]
        video_url = video.get("url") or video.get("webpage_url")

        opciones_descarga = {
            "quiet": False,
            "no_warnings": True,
            "outtmpl": "videos/%(id)s.%(ext)s",
            "format": "best",
            "merge_output_format": "mp4",
        }

        with YoutubeDL(opciones_descarga) as descarga:
            descarga.download([video_url])

        with open(ARCHIVO_NUEVO, "w") as f:
            f.write(video["id"])

        print("Vídeo pendiente descargado:", video["id"])

except SystemExit:
    raise
except Exception as error:
    print("Error al revisar TikTok:", error)
    raise
