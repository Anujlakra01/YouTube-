from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
import shutil

app = FastAPI(title="YT Auto Uploader Pro")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

os.makedirs("downloads", exist_ok=True)
os.makedirs("credentials", exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/upload_credentials")
async def upload_credentials(file: UploadFile = File(...)):
    if not file.filename.endswith(".json"):
        return JSONResponse({"error": "Only .json allowed"}, status_code=400)
    path = f"credentials/{file.filename}"
    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return {"message": "✅ Credentials Uploaded!"}

@app.post("/process_url")
async def process_url(url: str = Form(...)):
    return {"status": "success", "message": f"URL Received: {url} (Full auto upload jaldi add kar rahe hain)"}