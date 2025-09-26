from transformers import pipeline

# Create pipeline once
text_emotion_pipe = pipeline('text-classification', model='j-hartmann/emotion-english-distilroberta-base', return_all_scores=True)

def predict_text_emotion(text: str):
    # returns top emotion and scores
    out = text_emotion_pipe(text)
    # out is list[list[{'label','score'}]]
    scores = {d['label'].lower(): d['score'] for d in out[0]}
    top = max(out[0], key=lambda d: d['score'])
    return {'label': top['label'].lower(), 'score': float(top['score']), 'scores': scores}