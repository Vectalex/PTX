from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.db import engine
from app.models import Base
from app.routers.health import router as health_router
from app.routers.projects import router as projects_router
from app.routers.uploads import router as uploads_router
from app.routers.packaging import router as packaging_router
from app.routers.render import router as render_router
from app.routers.publish import router as publish_router
from app.config import settings

app = FastAPI(title="InstaBoost AI API", version="1.0.0")

# DB tables
Base.metadata.create_all(bind=engine)

# Routers
app.include_router(health_router)
app.include_router(projects_router)
app.include_router(uploads_router)
app.include_router(packaging_router)
app.include_router(render_router)
app.include_router(publish_router)

# Static files: serve /data as /files
data_dir = Path(settings.DATA_DIR)
data_dir.mkdir(parents=True, exist_ok=True)
app.mount("/files", StaticFiles(directory=str(data_dir)), name="files")
