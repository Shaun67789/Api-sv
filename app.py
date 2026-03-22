from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import yt_dlp
import uvicorn

# API Initialization
app = FastAPI(
    title="Rahat's Premium API",
    description="Video Downloader & Info API for Web/Telegram",
    version="1.0.0"
)

# Website connectivity setting (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. Home Endpoint
@app.get("/")
async def root():
    return {
        "status": "Online",
        "developer": "Rahat",
        "message": "Welcome to the API. Use /docs for testing."
    }

# 2. Video Info & Download Link Endpoint
@app.get("/video-info")
async def get_video_info(url: str):
    """
    Ei link-e video URL pathale sheta title, thumbnail ebong download link dibe.
    Example: /video-info?url=https://youtube.com/...
    """
    if not url:
        raise HTTPException(status_code=400, detail="Please provide a video URL")

    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'format': 'best', # Sobcheye bhalo quality link nibe
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            
            # API Response Data
            return {
                "success": True,
                "title": info.get('title'),
                "thumbnail": info.get('thumbnail'),
                "duration": f"{info.get('duration')} seconds",
                "uploader": info.get('uploader'),
                "download_url": info.get('url'),
                "platform": info.get('extractor_key')
            }
    except Exception as e:
        return {"success": False, "error": str(e)}


# --- SERVER RUNNING LOGIC ---
# Ekhon tumi 'python api.py' likhlei server cholbe
if __name__ == "__main__":
    print("🚀 Rahat's API is starting...")
    uvicorn.run(app, host="0.0.0.0", port=8000)