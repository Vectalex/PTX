from pydantic import BaseModel

class ProjectCreate(BaseModel):
    prompt: str
    niche: str = ""

class ProjectOut(BaseModel):
    id: int
    niche: str
    prompt: str
    status: str
    input_video_path: str | None = None
    output_video_path: str | None = None
    caption: str | None = None
    hashtags: str | None = None
    hooks: str | None = None

    class Config:
        from_attributes = True

class PackagingOut(BaseModel):
    caption: str
    hashtags: str
    hooks: str
