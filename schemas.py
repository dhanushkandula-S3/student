from pydantic import BaseModel, ConfigDict, Field


Score = Field(ge=0, le=100)


class studentcreate(BaseModel):
    name: str
    courseName: str
    html: int = Score
    css: int = Score
    javascript: int = Score
    python: int = Score
    react: int = Score


class studentresponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    courseName: str
    html: int
    css: int
    javascript: int
    python: int
    react: int
    total: int
    avg: int
    grade: str
    result: str