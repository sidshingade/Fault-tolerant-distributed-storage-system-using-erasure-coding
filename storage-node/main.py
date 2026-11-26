from fastapi import FastAPI, UploadFile
import os

app = FastAPI()

CHUNK_DIR = "chunks"

os.makedirs(CHUNK_DIR, exist_ok=True)

@app.get("/")
def home():
    return {"storage_node": "running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/store/{chunk_id}")
async def store_chunk(chunk_id: str, file: UploadFile):

    path = f"{CHUNK_DIR}/{chunk_id}"

    with open(path, "wb") as f:
        f.write(await file.read())

    return {"stored": chunk_id}

@app.get("/chunk/{chunk_id}")
def get_chunk(chunk_id: str):

    path = f"{CHUNK_DIR}/{chunk_id}"

    if not os.path.exists(path):
        return {"error": "chunk not found"}

    with open(path, "rb") as f:
        data = f.read()

    return {"chunk": data.hex()}