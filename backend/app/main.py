from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.config import settings

app = FastAPI(
    title="Music Mania API",
    description="A comprehensive song search engine with admin panel",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Music Mania API",
        "version": "1.0.0",
        "docs": "/docs",
        "admin_panel": "/api/admin",
        "main_channel": "https://t.me/renderflowofcbothub",
        "user_guide": "https://t.me/+SPCfo4sKm7NmYzE1",
        "support": "https://t.me/renderflowsupportofficialbot"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Backend is running"}

@app.get("/api/admin/status")
async def admin_status():
    """Admin panel status"""
    return {"status": "Admin panel is operational"}

@app.get("/api/search/songs")
async def search_songs(query: str = "", skip: int = 0, limit: int = 10):
    """Search songs endpoint"""
    return {
        "query": query,
        "skip": skip,
        "limit": limit,
        "results": [
            {
                "id": 1,
                "title": "Blinding Lights",
                "artist": "The Weeknd",
                "album": "After Hours",
                "year": 2019
            },
            {
                "id": 2,
                "title": "Shape of You",
                "artist": "Ed Sheeran",
                "album": "÷",
                "year": 2017
            }
        ],
        "total": 2
    }

@app.get("/api/search/artists")
async def search_artists(query: str = "", skip: int = 0, limit: int = 10):
    """Search artists endpoint"""
    return {
        "query": query,
        "skip": skip,
        "limit": limit,
        "results": [],
        "total": 0
    }

@app.get("/api/spotify/recommendations")
async def spotify_recommendations(artist_id: str = ""):
    """Get Spotify recommendations"""
    return {
        "artist_id": artist_id,
        "recommendations": [],
        "message": "Configure Spotify API keys in .env"
    }

@app.get("/api/lastfm/top")
async def lastfm_top(limit: int = 10):
    """Get Last.fm top tracks"""
    return {
        "limit": limit,
        "tracks": [],
        "message": "Configure Last.fm API keys in .env"
    }

@app.get("/api/musicbrainz/search")
async def musicbrainz_search(query: str = ""):
    """Search MusicBrainz database"""
    return {
        "query": query,
        "results": [],
        "message": "MusicBrainz search"
    }

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "error": str(exc)}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )