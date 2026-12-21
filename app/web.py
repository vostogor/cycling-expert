"""Подключение веб-интерфейса к существующему FastAPI."""

from pathlib import Path

from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.main import app


WEB_DIR = Path(__file__).resolve().parent / "web_assets"

app.mount(
    "/cycling-assets",
    StaticFiles(directory=WEB_DIR),
    name="cycling-assets",
)


@app.get("/", include_in_schema=False)
@app.get("/cycling", include_in_schema=False)
def home():
    return FileResponse(WEB_DIR / "index.html")
