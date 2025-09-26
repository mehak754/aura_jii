# backend/app.py
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import tempfile
import os

from models.text_emotion import predict_text_emotion
from models.audio_emotion import predict_audio_emotion, transcribe_audio
from models.face_emotion import predict_face_emotion
from responder import generate_empathic_response

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class AnalyzeRequest(BaseModel):
    mode: str  # text | mic | multimodal
    text: str = None

@app.post('/analyze/text')
async def analyze_text(req: AnalyzeRequest):
    if not req.text:
        raise HTTPException(status_code=400, detail="text missing")
    text_result = predict_text_emotion(req.text)
    return {"text_emotion": text_result}

@app.post('/analyze/audio')
async def analyze_audio(file: UploadFile = File(...), mode: str = Form('mic')):
    # Save temp file
    contents = await file.read()
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
        f.write(contents)
        path = f.name
    try:
        transcript = transcribe_audio(path)
        audio_emotion = predict_audio_emotion(path)
        return {"transcript": transcript, "audio_emotion": audio_emotion}
    finally:
        os.unlink(path)

@app.post('/analyze/multimodal')
async def analyze_multimodal(text: str = Form(None), audio: UploadFile = File(None), image: UploadFile = File(None)):
    # text: transcript (if available)
    results = {}
    if text:
        results['text_emotion'] = predict_text_emotion(text)
    if audio:
        contents = await audio.read()
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as f:
            f.write(contents)
            apath = f.name
        results['audio_emotion'] = predict_audio_emotion(apath)
        os.unlink(apath)
    if image:
        contents = await image.read()
        with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as f:
            f.write(contents)
            ipath = f.name
        results['face_emotion'] = predict_face_emotion(ipath)
        os.unlink(ipath)
    # build combined/weighted emotion per your priority
    combined = {
        # simple combination example (you can extend to confidences):
        'primary': results.get('text_emotion') or results.get('face_emotion') or results.get('audio_emotion'),
        'all': results
    }
    return combined

@app.post('/respond')
async def respond(mode: str = Form('text'), text: str = Form(None), audio: UploadFile = File(None), image: UploadFile = File(None)):
    # call analyze path internally then generate response
    multimodal = await analyze_multimodal(text=text, audio=audio, image=image)
    response = generate_empathic_response(multimodal)
    return {"response": response}

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)