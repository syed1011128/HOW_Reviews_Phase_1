from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import get_settings


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, debug=settings.debug)
    app.mount("/static", StaticFiles(directory="app/static", check_dir=False), name="static")

    @app.get("/health", tags=["system"])
    def health() -> dict[str, str]:
        return {"status": "ok", "app": settings.app_name}

    # Routers Phase 2+ e include hobe (auth, workspaces, batches, insights, replies, billing, pages)
    return app


app = create_app()
