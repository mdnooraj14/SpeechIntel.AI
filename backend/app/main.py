from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import engine, Base
from app.api.routes import transcribe, summary
import os
import contextlib

@contextlib.asynccontextmanager
async def lifespan(app: FastAPI):
    # Setup database tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Cleanup on shutdown if needed

def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
        openapi_url=f"{settings.API_V1_STR}/openapi.json",
        lifespan=lifespan
    )

    # Setup CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"], # In production, restrict to frontend URL
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Ensure upload directory exists
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

    # Include routers
    app.include_router(transcribe.router, prefix=f"{settings.API_V1_STR}/audio", tags=["Audio"])
    app.include_router(summary.router, prefix=f"{settings.API_V1_STR}/summary", tags=["AI Summary"])

    @app.get("/")
    def root():
        return {"message": "Welcome to the AI Speech Intelligence Platform API"}

    return app

app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

