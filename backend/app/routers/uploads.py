from pathlib import Path
import os

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session

from app.config import settings
from app.db import get_db
from app.models import Project

router = APIRouter(prefix="/projects", tags=["uploads"])

ALLOWED_EXT = {".mp4", ".mov", ".mkv", ".avi", ".webm"}

@router.post("/{project_id}/video")
async def upload_video(project_id: int, video: UploadFile = File(...), db: Session = Depends(get_db)):
    p = db.get(Project, project_id)
    if not p:
        raise HTTPException(status_code=404, detail="Project not found")

    if not video.filename:
        raise HTTPException(status_code=400, detail="Invalid file")

    ext = Path(video.filename).suffix.lower()
    if ext and ext not in ALLOWED_EXT:
        raise HTTPException(status_code=400, detail=f"Unsupported extension: {ext}")

    data_dir = Path(settings.DATA_DIR)
    project_dir = data_dir / str(project_id)
    project_dir.mkdir(parents=True, exist_ok=True)

    safe_name = f"input{ext or '.mp4'}"
    dest = project_dir / safe_name

    try:
        with dest.open("wb") as f:
            while True:
                chunk = await video.read(1024 * 1024)
                if not chunk:
                    break
                f.write(chunk)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Write failed: {e}")

    p.input_video_path = str(dest)
    p.status = "video_uploaded"
    db.add(p)
    db.commit()

    return {"ok": True, "saved_as": str(dest)}
