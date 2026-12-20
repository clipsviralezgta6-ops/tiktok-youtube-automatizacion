
import os
from yt_dlp import YoutubeDL

CUENTA = "https://www.tiktok.com/@danirepclips"

os.makedirs("videos", exist_ok=True)

opciones = {
    "quiet": False,
    "no_warnings": True,
    "playlist_items": "1",
    "outtmpl": "videos/%(id)s.%(ext)s",
    "format": "best",
    "merge_output_format": "mp4",
}

try:
    with YoutubeDL(opciones) as yt:
        print("Buscando el último vídeo...")
        yt.download([CUENTA])
    print("Comprobación terminada.")
except Exception as error:
    print(f"No se pudo obtener el vídeo: {error}")
