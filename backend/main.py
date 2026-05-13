from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

@app.get("/")
def root(): 
    return {
        "message":"FastApi server is running"
    }