import subprocess
import whisper
import requests

from fastapi import FastAPI, UploadFile, File, HTTPException

app = FastAPI()

model = whisper.load_model("base")

OLLAMA_URL = "http://ollama:11434/api/generate"
OLLAMA_MODEL = "qwen2.5:0.5b"

@app.post("/summarize")
async def summarize_video(file: UploadFile = File(...)):
    video_path = f"videos/{file.filename}"

    with open(video_path, "wb") as f:
        f.write(await file.read())

    audio_path = video_path + ".mp3"

    subprocess.run([
        "ffmpeg",
        "-i", video_path,
        "-vn",
        "-acodec", "mp3",
        audio_path
    ])

    result = model.transcribe(audio_path)

    transcript = result["text"]

    prompt = f"""
    Summarize this video transcript in bullet points:

    {transcript}
    """

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    payload = response.json()

    if not response.ok:
        raise HTTPException(
            status_code=502,
            detail=payload.get("error") or f"Ollama request failed with status {response.status_code}."
        )

    summary = payload.get("response")
    if not summary:
        raise HTTPException(
            status_code=502,
            detail=payload.get("error") or f"Ollama model '{OLLAMA_MODEL}' is unavailable or returned no summary."
        )

    return {
        "transcript": transcript,
        "summary": summary
    }