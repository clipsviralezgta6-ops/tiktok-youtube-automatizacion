
import os
import glob
import json
import google.auth.transport.requests
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

REFRESH_TOKEN = os.environ["YOUTUBE_REFRESH_TOKEN"]
CLIENT_ID = os.environ["YOUTUBE_CLIENT_ID"]
CLIENT_SECRET = os.environ["YOUTUBE_CLIENT_SECRET"]

if not os.path.exists("videos/nuevo_video.txt"):
    print("No hay ningún vídeo nuevo para subir.")
    exit()

with open("videos/nuevo_video.txt", "r") as f:
    video_id = f.read().strip()

videos = glob.glob(f"videos/{video_id}.*")
videos = [v for v in videos if v.lower().endswith(".mp4")]

if not videos:
    raise Exception("No se encuentra el MP4 del vídeo nuevo.")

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
            "title": "Vídeo viral #shorts",
            "description": "Vídeo compartido con autorización del creador. #shorts",
            "tags": ["shorts", "viral"],
            "categoryId": "24"
        },
        "status": {
            "privacyStatus": "private",
            "selfDeclaredMadeForKids": False
        }
    },
    media_body=MediaFileUpload(video, mimetype="video/mp4", resumable=True)
)

response = request.execute()

print("Vídeo subido correctamente:", response["id"])

with open("videos/publicados.json", "r") as f:
    publicados = json.load(f)

publicados.append(video_id)

with open("videos/publicados.json", "w") as f:
    json.dump(publicados, f)

os.remove("videos/nuevo_video.txt")
os.remove(video)
