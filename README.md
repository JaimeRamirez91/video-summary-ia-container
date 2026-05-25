# Video Summarizer API (Whisper + Ollama)

FastAPI service that:
- receives a video file,
- extracts audio with `ffmpeg`,
- transcribes with Whisper,
- summarizes transcript using Ollama.

## Requirements

- Python 3.11+
- `ffmpeg` installed
- Docker + Docker Compose (for containerized run)

## Project Structure

- `main.py`: FastAPI app and `/summarize` endpoint
- `requirements.txt`: Python dependencies
- `Dockerfile`: API container image
- `compose.yml`: API + Ollama services
- `videos/`: uploaded videos and extracted audio files

## Usage (Docker Compose - Recommended)

1. Start services:

```bash
docker compose -f compose.yml up --build -d
```

2. Pull the model used by the API (`qwen2.5:0.5b`) into Ollama:

```bash
docker exec -it ollama ollama pull qwen2.5:0.5b
```

3. Call the API:

```bash
curl -X POST "http://localhost:8089/summarize" \
  -F "file=@/absolute/path/to/your/video.mp4"
```

Or use the integrated UI:

- `http://localhost:8089/`

4. View logs if needed:

```bash
docker compose -f compose.yml logs -f app
docker compose -f compose.yml logs -f ollama
```

5. Stop services:

```bash
docker compose -f compose.yml down
```

## Usage (Local Python)

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Ensure Ollama is running locally and update `OLLAMA_URL` in `main.py` if needed.
   - Default in code: `http://ollama:11434/api/generate` (Docker network hostname)
   - For local Ollama, set it to: `http://localhost:11434/api/generate`

4. Pull model:

```bash
ollama pull qwen2.5:0.5b
```

5. Run API:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

6. Send request:

```bash
curl -X POST "http://localhost:8000/summarize" \
  -F "file=@/absolute/path/to/your/video.mp4"
```

Or use the integrated UI:

- `http://localhost:8000/`

## API

Interactive API docs:
- Docker Compose: `http://localhost:8089/docs`
- Local run: `http://localhost:8000/docs`

### `POST /summarize`

Uploads a video and returns:
- `transcript`: full transcript from Whisper
- `summary`: bullet-point summary from Ollama

Response example:

```json
{
  "transcript": "...",
  "summary": "- Point 1\n- Point 2"
}
```

## Notes

- Whisper model loaded in code: `base`
- Summarizer model loaded from Ollama: `qwen2.5:0.5b`
- Uploaded files are stored under `videos/`
- Audio file is created as `<video_filename>.mp3`
