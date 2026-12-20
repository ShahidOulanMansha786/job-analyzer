from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from analyzer import analyze, JobPost

app = FastAPI(title="Job Post Analyzer")


# What the caller must send
class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=50, max_length=20_000)


# A simple "am I alive?" check, used later by uptime monitors
@app.get("/health")
def health():
    return {"status": "ok"}


# The main endpoint
@app.post("/analyze", response_model=JobPost)
def analyze_job(request: AnalyzeRequest):
    try:
        return analyze(request.text)
    except RuntimeError:
        raise HTTPException(
            status_code=502,
            detail="The AI model did not return a valid answer. Please try again.",
        )