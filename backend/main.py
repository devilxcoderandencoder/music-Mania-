import uvicorn
from app.config import settings

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🎵  MUSIC MANIA - BACKEND SERVER")
    print("="*70)
    print(f"\n📍 Server Running: http://{settings.HOST}:{settings.PORT}")
    print(f"📚 API Docs (Swagger): http://{settings.HOST}:{settings.PORT}/docs")
    print(f"🔍 ReDoc: http://{settings.HOST}:{settings.PORT}/redoc")
    print(f"\n📢 Main Channel: https://t.me/renderflowofcbothub")
    print(f"📖 User Guide: https://t.me/+SPCfo4sKm7NmYzE1")
    print(f"🆘 Support: https://t.me/renderflowsupportofficialbot")
    print("\n" + "="*70 + "\n")
    
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level="info"
    )