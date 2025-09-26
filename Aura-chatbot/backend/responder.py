# backend/responder.py
import os
import openai
openai.api_key = os.getenv('OPENAI_API_KEY', '')

SYSTEM_PROMPT = "You are an empathetic mental health support assistant. Keep responses compassionate, non-judgmental, brief (max 200 words), and provide coping tips if appropriate. Always encourage seeking professional help if suicidal or severe mental health crisis is detected."

def generate_empathic_response(multimodal_result: dict):
    # Prepare a short context describing detected emotions and confidences
    primary = multimodal_result.get('primary')
    details = multimodal_result.get('all', {})
    ctx = f"Detected primary emotion: {primary}. Details: {details}"

    prompt = f"User context: {ctx}\n\nWrite a single empathetic reply appropriate for a mental health support chatbot."

    if not openai.api_key:
        # fallback simple template
        return fallback_response(primary, details)

    resp = openai.ChatCompletion.create(
        model='gpt-4o-mini',
        messages=[{'role': 'system', 'content': SYSTEM_PROMPT}, {'role': 'user', 'content': prompt}],
        max_tokens=300,
        temperature=0.6
    )
    return resp['choices'][0]['message']['content'].strip()


def fallback_response(primary, details):
    label = primary.get('label') if isinstance(primary, dict) else str(primary)
    if 'angry' in label:
        return "I can hear/hear the intensity in your words — anger is valid. Would you like some grounding exercises or to describe what just happened?"
    if 'sad' in label or 'depress' in label:
        return "I'm sorry you're feeling so low. It might help to try a small grounding exercise or tell me what's been on your mind. If you feel overwhelmed, please consider contacting a professional or a crisis helpline."
    return "Thanks for sharing. Tell me more when you're ready — I'm listening."