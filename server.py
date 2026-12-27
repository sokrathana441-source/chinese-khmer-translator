import os, uuid, shutil
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

ROOT=Path(__file__).resolve().parent.parent
UPLOAD_DIR=Path(os.getenv("UPLOAD_DIR", str(ROOT/"uploads")))
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
MAX_MB=int(os.getenv("MAX_UPLOAD_MB","500"))
app=FastAPI(title="Chinese to Khmer AI Translator V2.1")
origins=os.getenv("CORS_ORIGINS","*").split(",")
app.add_middleware(CORSMiddleware,allow_origins=origins,allow_methods=["GET","POST","OPTIONS"],allow_headers=["*"])
JOBS={}

@app.get("/api/health")
def health():
    return {"ok":True,"service":"Chinese to Khmer AI Translator V2.1","stage":"cloud-upload-api","ai_pipeline_configured":False,"max_upload_mb":MAX_MB,"message":"Backend online; AI worker must be configured separately."}

@app.post("/api/jobs")
async def create_job(file:UploadFile=File(...),source_language:str=Form("zh"),target_language:str=Form("km"),voice_mode:str=Form("male_female"),style:str=Form("drama"),original_audio:str=Form("keep"),subtitle_mode:str=Form("both")):
    ext=Path(file.filename or "").suffix.lower()
    if ext not in {".mp4",".mov",".mkv",".webm",".mp3",".wav",".m4a",".aac"}:
        raise HTTPException(400,"Unsupported media format")
    job_id=uuid.uuid4().hex[:12]
    dest=UPLOAD_DIR/f"{job_id}{ext}"
    size=0
    try:
        with dest.open("wb") as out:
            while chunk:=await file.read(1024*1024):
                size+=len(chunk)
                if size>MAX_MB*1024*1024:
                    out.close(); dest.unlink(missing_ok=True)
                    raise HTTPException(413,f"File exceeds {MAX_MB} MB limit")
                out.write(chunk)
    finally:
        await file.close()
    settings={"source_language":source_language,"target_language":target_language,"voice_mode":voice_mode,"style":style,"original_audio":original_audio,"subtitle_mode":subtitle_mode}
    JOBS[job_id]={"job_id":job_id,"status":"uploaded_waiting_for_ai_worker","filename":file.filename,"size_bytes":size,"settings":settings}
    return {"job_id":job_id,"status":"uploaded_waiting_for_ai_worker","stored":True,"message":"វីដេអូបាន Upload ទៅ Cloud Server។ AI Worker មិនទាន់បានភ្ជាប់ទេ។"}

@app.get("/api/jobs/{job_id}")
def job_status(job_id:str):
    job=JOBS.get(job_id)
    if not job: raise HTTPException(404,"Job not found (job registry is temporary in this starter)")
    return job

@app.get("/")
def root():
    return JSONResponse({"service":"Chinese to Khmer AI Translator V2.1","health":"/api/health","ui":"Deploy frontend/index.html as a static site."})
