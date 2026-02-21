from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(title="NSE Trading Assistant MVP", version="0.1.0")
app.include_router(router)


@app.on_event("startup")
async def startup_event():
    """Preload instrument cache on startup"""
    try:
        from app.utils.instrument_cache import preload_cache
        import threading
        
        # Load cache in background thread to not block startup
        def load_cache():
            print("📥 Loading instrument cache...")
            preload_cache()
            print("✅ Instrument cache ready")
        
        thread = threading.Thread(target=load_cache, daemon=True)
        thread.start()
    except Exception as e:
        print(f"⚠️  Failed to preload instrument cache: {e}")
