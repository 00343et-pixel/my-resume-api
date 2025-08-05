from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
import json
import os

app = FastAPI()

# 把專案資料夾裡的靜態檔案掛載到 /static 路徑
app.mount("/static", StaticFiles(directory="."), name="static")

@app.get("/")
def read_root():
    return {"message": "歡迎來到我的履歷 API"}

# 讀取履歷 JSON 並提供 API
@app.get("/resume")
def get_resume():
    try:
        with open("resume.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="resume.json not found")

@app.get("/api/resume")
def get_resume():
    try:
        with open("resume.json", "r", encoding="utf-8") as f:
            resume_data = json.load(f)
        return JSONResponse(content=resume_data)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="找不到 resume.json 檔案")
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="resume.json 格式錯誤")

@app.get("/index.html")
def get_index():
    # 傳回根目錄的 index.html 檔案
    index_path = os.path.join(os.getcwd(), "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    else:
        raise HTTPException(status_code=404, detail="找不到 index.html")
