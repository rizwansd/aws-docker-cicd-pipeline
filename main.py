#Backend API 
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "Live", "message": "Automated CI/CD Pipeline is working!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
