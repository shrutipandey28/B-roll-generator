import webbrowser
import json
import subprocess
from services.gemini_service import generate_broll_plan
from generate_ppt import generate_ppt
from services.whisper_service import transcribe_video
from fastapi import FastAPI, UploadFile, File
import os
LAST_VIDEO_PATH = None

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
def home():
    return {
        "message": "B-Roll Visionary Backend Running"
    }

@app.post("/upload-video")
async def upload_video(file: UploadFile = File(...)):
    global LAST_VIDEO_PATH
    file_path = os.path.join(UPLOAD_DIR, file.filename)


    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    LAST_VIDEO_PATH = file_path
    return {
        "filename": file.filename,
        "saved_to": file_path,
        "status": "uploaded successfully"
    }
@app.post("/generate-transcript")
async def generate_transcript():

    global LAST_VIDEO_PATH

    result = transcribe_video(LAST_VIDEO_PATH)

    return result
@app.post("/generate-broll")
async def generate_broll():

    with open("transcripts/transcript.json", "r") as f:
        transcript = json.load(f)

    segments = transcript["segments"]

    result = generate_broll_plan(segments)

    result = result.replace("```json", "")
    result = result.replace("```", "")

    with open("broll_plans/broll_plan.json", "w") as f:
        f.write(result.strip())

    return {
        "status": "broll generated successfully"
    }
@app.post("/generate-ppt")
async def generate_ppt_endpoint():

    generate_ppt()

    return {
        "status": "ppt generated successfully"
    }
@app.post("/generate-images")
async def generate_images():

    subprocess.run([
        "libreoffice",
        "--headless",
        "--convert-to",
        "pdf",
        "generated_slides/broll_slides.pptx",
        "--outdir",
        "generated_images"
    ])

    subprocess.run([
        "pdftoppm",
        "-png",
        "generated_images/broll_slides.pdf",
        "generated_images/slide"
    ])

    return {
        "status": "images generated successfully"
    }
@app.post("/generate-video")
async def generate_video():

    global LAST_VIDEO_PATH

    print("LAST_VIDEO_PATH =", LAST_VIDEO_PATH)

    if LAST_VIDEO_PATH is None:
        return {
            "error": "No video uploaded. Please run /upload-video first."
        }

    subprocess.run([
    "ffmpeg",
    "-y",
    "-i", LAST_VIDEO_PATH,
    "-i", "generated_images/slide-1.png",
    "-i", "generated_images/slide-2.png",
    "-i", "generated_images/slide-3.png",

    "-filter_complex",
    "[1:v]scale=220:400[s1];"
    "[2:v]scale=220:400[s2];"
    "[3:v]scale=220:400[s3];"

    "[0:v][s1]overlay=240:450:enable='between(t,16.96,29.92)'[v1];"
    "[v1][s2]overlay=240:450:enable='between(t,29.92,47.44)'[v2];"
    "[v2][s3]overlay=240:450:enable='between(t,47.44,59.12)'[vout]",

    "-map", "[vout]",
    "-map", "0:a",

    "-c:v", "libx264",
    "-c:a", "copy",

    "final_output/final_video.mp4"
], check=True)

    return {
        "status": "video generated successfully"
    }
@app.post("/process-video")
async def process_video():
    print("LAST_VIDEO_PATH =", LAST_VIDEO_PATH)
    result = transcribe_video(LAST_VIDEO_PATH)

    with open("transcripts/transcript.json", "r") as f:
        transcript = json.load(f)

    segments = transcript["segments"]

    print("Using existing broll_plan.json")

    generate_ppt()

    subprocess.run([
        "libreoffice",
        "--headless",
        "--convert-to",
        "pdf",
        "generated_slides/broll_slides.pptx",
        "--outdir",
        "generated_images"
    ])

    subprocess.run([
        "pdftoppm",
        "-png",
        "generated_images/broll_slides.pdf",
        "generated_images/slide"
    ])

    subprocess.run([
    "ffmpeg",
    "-y",

    "-i", LAST_VIDEO_PATH,
    "-i", "generated_images/slide-1.png",
    "-i", "generated_images/slide-2.png",
    "-i", "generated_images/slide-3.png",

    "-filter_complex",

    "[1:v]scale=220:400[s1];"
    "[2:v]scale=220:400[s2];"
    "[3:v]scale=220:400[s3];"

    "[0:v][s1]overlay=240:450:enable='between(t,16.96,29.92)'[v1];"

    "[v1][s2]overlay=240:450:enable='between(t,29.92,47.44)'[v2];"

    "[v2][s3]overlay=240:450:enable='between(t,47.44,59.12)'[vout]",

    "-map", "[vout]",
    "-map", "0:a",

    "-c:v", "libx264",
    "-c:a", "copy",

    "final_output/final_video.mp4"
], check=True)

    return {
        "status": "processing complete"
    }


if __name__ == "__main__":
    import uvicorn
    import webbrowser
    import threading
    import time

    def open_docs():
        time.sleep(3)
        webbrowser.open("http://127.0.0.1:8000/docs")

    threading.Thread(target=open_docs).start()

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=False
    )