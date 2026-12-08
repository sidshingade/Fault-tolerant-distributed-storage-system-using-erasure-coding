from fastapi import FastAPI

app = FastAPI()

metadata_db = {}

@app.get("/")
def home():
    return {"metadata_service": "running"}

@app.post("/metadata/{file_id}")
def save_metadata(file_id: str, data: dict):

    metadata_db[file_id] = data

    return {"saved": file_id}

@app.get("/metadata/{file_id}")
def get_metadata(file_id: str):

    return metadata_db.get(file_id, {})
