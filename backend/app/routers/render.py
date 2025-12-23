from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Project
from app.worker.tasks import render_video_task

router = APIRouter(prefix="/projects", tags=["render"])

@router.post("/{project_id}/render")
def render(project_id: int, db: Session = Depends(get_db)):
    p = db.get(Project, project_id)
    if not p:
        raise HTTPException(status_code=404, detail="Project not found")
    if not p.input_video_path:
        raise HTTPException(status_code=400, detail="Upload a video first")

    job = render_video_task.delay(project_id)
    p.status = "render_queued"
    db.add(p)
    db.commit()

    return {"ok": True, "task_id": job.id}

@router.get("/{project_id}/status")
def status(project_id: int, db: Session = Depends(get_db)):
    p = db.get(Project, project_id)
    if not p:
        raise HTTPException(status_code=404, detail="Project not found")
    return {
        "id": p.id,
        "status": p.status,
        "input_video_path": p.input_video_path,
        "output_video_path": p.output_video_path,
        "caption": p.caption,
        "hashtags": p.hashtags,
        "hooks": p.hooks,
    }
