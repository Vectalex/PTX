from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Project

router = APIRouter(prefix="/projects", tags=["publish"])

@router.post("/{project_id}/publish")
def publish(project_id: int, db: Session = Depends(get_db)):
    # MVP: No automation by default (avoid any ToS issues).
    p = db.get(Project, project_id)
    if not p:
        raise HTTPException(status_code=404, detail="Project not found")

    if not p.caption:
        raise HTTPException(status_code=400, detail="Generate packaging first")

    # You can integrate the official Instagram Graph API later.
    return {
        "ok": True,
        "note": "MVP: publicação automática desativada. Copia a legenda/hashtags e publica manualmente no Instagram.",
        "caption": p.caption,
        "hashtags": p.hashtags,
    }
