from fastapi import FastAPI

from . import store
from .models import Blog

# build variant 4
app = FastAPI(title="Blog service", version="0.1.4")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/blogs")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/blogs")
def create(item: Blog):
    store.add(item.name)
    return item
