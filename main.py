from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import edge_tts
import io

app = FastAPI()

VOICE = "hi-IN-MadhurNeural" 

@app.post("/tts")
async def text_to_speech(data: dict):
    text = data.get("text", "")
    if not text:
        return {"error": "No text provided"}

    communicate = edge_tts.Communicate(text, VOICE)
    audio_bytes = io.BytesIO()

    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_bytes.write(chunk["data"])

    audio_bytes.seek(0)
    return StreamingResponse(audio_bytes, media_type="audio/mpeg")
  
