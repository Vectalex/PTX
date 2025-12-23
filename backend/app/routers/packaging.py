from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Project
from app.schemas import PackagingOut
from app.services.packaging import build_packaging

router = APIRouter(prefix="/projects", tags=["packaging"])

@router.post("/{project_id}/packaging", response_model=PackagingOut)
def generate_packaging(project_id: int, db: Session = Depends(get_db)):
    p = db.get(Project, project_id)
    if not p:
        raise HTTPException(status_code=404, detail="Project not found")

    pkg = build_packaging(p.prompt or "", p.niche or "")
    p.caption = pkg["caption"]
    p.hashtags = pkg["hashtags"]
    p.hooks = pkg["hooks"]
    p.status = "packaged"
    db.add(p)
    db.commit()

    return PackagingOut(**pkg)
