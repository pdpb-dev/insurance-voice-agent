from fastapi import FastAPI
from app.call_handler.router import call_router
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(
    title="Insurance Voice Bot",
    version="1.0.0",
    docs_url="/docs",
    redoc_url=None
)

# Register the Twilio webhook router
app.include_router(call_router, prefix="/voice-bot")

app.mount("/static", StaticFiles(directory="static"), name="static")

# Optional: add a health check
@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}
