from fastapi import FastAPI

app = FastAPI(title="API Project", version="0.1.0")


@app.get("/")
def read_root():
    return {"message": "Hello World", "status": "success"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
