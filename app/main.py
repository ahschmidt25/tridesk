from fastapi import FastAPI

app = FastAPI(title="TriageDesk")


@app.get("/health")
def health_check():
    return {"status": "ok"}