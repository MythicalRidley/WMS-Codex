from fastapi import FastAPI

app = FastAPI(title="WMS API")

@app.get("/")
def read_root():
    return {"message": "WMS API is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
