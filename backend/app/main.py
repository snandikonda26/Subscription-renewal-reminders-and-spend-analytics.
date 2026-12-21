from fastapi import FastAPI

app = FastAPI(title="Subscription Tracker API")


@app.get("/health")
def health():
    return {"status": "ok"}