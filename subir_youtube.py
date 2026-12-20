import os
import glob
import pickle
import google.auth.transport.requests
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

REFRESH_TOKEN = os.environ["YOUTUBE_REFRESH_TOKEN"]
CLIENT_ID = os.environ["YOUTUBE_CLIENT_ID"]
CLIENT_SECRET = os.environ["YOUTUBE_CLIENT_SECRET"]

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

videos = glob.glob("videos/*.mp4")

if not videos:
    print("No hay vídeos para subir.")
    exit()

video = videos[0]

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
