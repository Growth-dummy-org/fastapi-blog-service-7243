from pydantic import BaseModel


class Blog(BaseModel):
    id: int
    name: str
    done: bool = False
    archived: str | None = None
