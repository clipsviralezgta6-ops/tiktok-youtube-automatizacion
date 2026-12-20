

import os
import json
from yt_dlp import YoutubeDL

CUENTA = "https://www.tiktok.com/@danirepclips"
ARCHIVO_ESTADO = "videos/publicados.json"

os.makedirs("videos", exist_ok=True)

if os.path.exists(ARCHIVO_ESTADO):
    with open(ARCHIVO_ESTADO, "r") as f:
        publicados = json.load(f)
else:
    publicados = []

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
        info = yt.extract_info(CUENTA, download=False)
        entradas = info.get("entries") or [info]
        video = next((v for v in entradas if v), None)

        if not video:
            print("No se encontró ningún vídeo.")
        elif video["id"] in publicados:
            print("Este vídeo ya está registrado.")
        else:
            yt.download([video["webpage_url"]])
            with open("videos/nuevo_video.txt", "w") as f:
                f.write(video["id"])
            print("Vídeo nuevo descargado:", video["id"])

except Exception as error:
    print(f"No se pudo obtener el vídeo: {error}")
