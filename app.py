import time
from fastapi import FastAPI
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Grey-Nox API")
app.add_middleware(GZipMiddleware, minimum_size=500)

START_TIME = time.time()

@app.get("/")
async def home():
    return FileResponse("index.html", headers={"Cache-Control": "no-cache"})

@app.get("/api/status")
async def status():
    return {
        "status": "online",
        "uptime_seconds": round(time.time() - START_TIME, 2),
        "stack": "Python / FastAPI / Uvicorn"
    }


app.mount("/", StaticFiles(directory="."), name="static")
