import tempfile
from pathlib import Path

from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import Response

from app.schemas.response import VoiceTranscription, SynthesisRequest
from app.services.speech import transcribe_audio as do_transcribe
from app.services.speech import synthesize_speech as do_synthesize

voice_router = APIRouter()


@voice_router.post("/transcribe", response_model=VoiceTranscription)
async def transcribe_audio(file: UploadFile = File(...)):
    suffix = Path(file.filename or "audio.wav").suffix
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    try:
        transcript = do_transcribe(tmp_path)
    finally:
        Path(tmp_path).unlink(missing_ok=True)

    if transcript is None:
        raise HTTPException(status_code=500, detail="Transcription failed")

    return VoiceTranscription(transcript=transcript, confidence=0.9)


@voice_router.post("/synthesize")
async def synthesize_speech(req: SynthesisRequest):
    audio = do_synthesize(req.text)
    if audio is None:
        raise HTTPException(status_code=500, detail="Speech synthesis failed")
    return Response(content=audio, media_type="audio/wav")
