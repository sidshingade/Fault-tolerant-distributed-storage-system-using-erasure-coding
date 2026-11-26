from fastapi import FastAPI, UploadFile
import requests
import uuid

from erasure import split_file

app = FastAPI()

STORAGE_NODES = [
    "http://node1:8000",
    "http://node2:8000",
    "http://node3:8000",
    "http://node4:8000"
]

METADATA_SERVICE = "http://metadata:8000"

@app.get("/")
def home():
    return {"message": "Fault Tolerant Distributed Storage"}

@app.post("/upload")
async def upload_file(file: UploadFile):

    content = await file.read()

    file_id = str(uuid.uuid4())

    chunks = split_file(content, 4)

    metadata = {}

    for index, chunk in enumerate(chunks):

        node = STORAGE_NODES[index]

        chunk_id = f"{file_id}_{index}"

        requests.post(
            f"{node}/store/{chunk_id}",
            files={"file": chunk}
        )

        metadata[chunk_id] = node

    requests.post(
        f"{METADATA_SERVICE}/metadata/{file_id}",
        json=metadata
    )

    return {
        "file_id": file_id,
        "stored_chunks": len(chunks)
    }