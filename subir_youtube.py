
import os
import glob
import json
from pathlib import Path

import google.auth.transport.requests
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

REFRESH_TOKEN = os.environ["YOUTUBE_REFRESH_TOKEN"]
CLIENT_ID = os.environ["YOUTUBE_CLIENT_ID"]
CLIENT_SECRET = os.environ["YOUTUBE_CLIENT_SECRET"]

CARPETA = Path("videos")
ARCHIVO_NUEVO = CARPETA / "nuevo_video.txt"
ARCHIVO_HISTORIAL = CARPETA / "publicados.json"

if not ARCHIVO_NUEVO.exists():
    print("No hay ningun video nuevo para subir.")
    raise SystemExit(0)

video_id = ARCHIVO_NUEVO.read_text().strip()

if ARCHIVO_HISTORIAL.exists():
    publicados = json.loads(ARCHIVO_HISTORIAL.read_text())
else:
    publicados = []

if video_id in publicados:
    print("Este video ya esta publicado.")
    raise SystemExit(0)

videos = glob.glob(str(CARPETA / f"{video_id}.*"))
videos = [v for v in videos if v.lower().endswith(".mp4")]

if not videos:
    raise Exception("No se encuentra el MP4 del video nuevo.")

video = videos[0]

creds = Credentials(
    None,
    refresh_token=REFRESH_TOKEN,
    token_uri="https://oauth2.googleapis.com/token",
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    scopes=["https://www.googleapis.com/auth/youtube.upload"]
)

creds.refresh(google.auth.transport.requests.Request())
youtube = build("youtube", "v3", credentials=creds)

request = youtube.videos().insert(
    part="snippet,status",
    body={
        "snippet": {
            "title": "GTA 6 🔥 Los mejores momentos de DaniRep 😂 #GTA6 #DaniRep #Shorts",
            "description": "Los mejores clips de DaniRep jugando a GTA 6. 🔥😂 #GTA6 #DaniRep #GTA6Gameplay #Shorts #Gaming #Viral",
            "tags": [
                "GTA 6",
                "GTA6",
                "DaniRep",
                "GTA6 Gameplay",
                "Gaming",
                "Shorts",
                "Viral"
            ],
            "categoryId": "20"
        },
        "status": {
            "privacyStatus": "public",
            "selfDeclaredMadeForKids": False
        }
    },
    media_body=MediaFileUpload(
        video,
        mimetype="video/mp4",
        resumable=True
    )
)

response = request.execute()

print("Video subido correctamente:", response["id"])

publicados.append(video_id)

ARCHIVO_HISTORIAL.write_text(
    json.dumps(publicados, ensure_ascii=False, indent=2)
)

ARCHIVO_NUEVO.unlink()
os.remove(video)

print("Historial actualizado correctamente.")
