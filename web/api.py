from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

SYS_FILE = "../system_engine/system_data.json"
PRED_FILE = "../gui/prediction.json"

@app.get("/system")
def get_system():
    with open(SYS_FILE) as f:
        return json.load(f)

@app.get("/prediction")
def get_prediction():
    with open(PRED_FILE) as f:
        return json.load(f)
