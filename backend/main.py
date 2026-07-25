from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.models import URLRequest
from backend.services.analyzer import analyze_website

app = FastAPI(
    title="Page Pulse API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Page Pulse API!"
    }


@app.post("/analyze")
def analyze(request: URLRequest):
    return analyze_website(request.url)