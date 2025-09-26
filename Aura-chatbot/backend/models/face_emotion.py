# backend/models/face_emotion.py
from fer import FER
import cv2

detector = FER(mtcnn=True)

def predict_face_emotion(image_path: str):
    img = cv2.imread(image_path)
    if img is None:
        return {'label': 'unknown', 'score': 0.0}
    results = detector.detect_emotions(img)
    if not results:
        return {'label': 'neutral', 'score': 0.0}
    # fer returns list of face detections; we take the most confident face
    face = max(results, key=lambda r: max(r['emotions'].values()))
    emotions = face['emotions']
    top = max(emotions.items(), key=lambda kv: kv[1])
    return {'label': top[0], 'score': float(top[1]), 'scores': emotions}