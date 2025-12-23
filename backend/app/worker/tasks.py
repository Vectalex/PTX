from pathlib import Path
import shutil

from celery.utils.log import get_task_logger
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings
from app.models import Project, Base
from app.worker.celery_app import celery_app

logger = get_task_logger(__name__)

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@celery_app.task(bind=True)
def render_video_task(self, project_id: int):
    db = SessionLocal()
    try:
        p = db.get(Project, project_id)
        if not p or not p.input_video_path:
            raise RuntimeError("Project/video not found")

        input_path = Path(p.input_video_path)
        out_path = Path(settings.DATA_DIR) / str(project_id) / "output.mp4"
        out_path.parent.mkdir(parents=True, exist_ok=True)

        # MVP "render": just copy input -> output to validate pipeline.
        shutil.copyfile(input_path, out_path)

        p.output_video_path = str(out_path)
        p.status = "render_done"
        db.add(p)
        db.commit()

        return {"ok": True, "output": str(out_path)}
    except Exception as e:
        logger.exception("Render failed")
        if db:
            p = db.get(Project, project_id)
            if p:
                p.status = "render_error"
                db.add(p)
                db.commit()
        raise
    finally:
        db.close()
