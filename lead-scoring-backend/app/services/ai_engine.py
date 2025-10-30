import os
from typing import Dict, Tuple

USE_GEMINI = os.getenv('USE_GEMINI', 'false').lower() == 'true'
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')

def _map_label_to_points(label: str) -> int:
    label = (label or '').strip().lower()
    if label == 'high':
        return 50
    if label == 'medium':
        return 30
    return 10

def call_gemini_stub(lead: Dict, offer: Dict) -> Tuple[str, str]:
    bio = (lead.get('linkedin_bio') or '').lower()
    keywords_high = ['interested','evaluate','purchase','buy','looking','outreach','growth']
    keywords_medium = ['explore','research','curious','learn','pilot']
    if any(k in bio for k in keywords_high):
        return 'High', 'Stub: strong buying signals in bio.'
    if any(k in bio for k in keywords_medium):
        return 'Medium', 'Stub: exploratory language in bio.'
    return 'Low', 'Stub: no clear buying signals.'

def call_gemini(lead: Dict, offer: Dict) -> Tuple[str, str]:
    try:
        import google.generativeai as genai
    except Exception as e:
        raise RuntimeError('Gemini client not available. Install google-generativeai and configure credentials.') from e

    prompt = f"""You are an assistant that classifies buying intent.
Offer: {offer}
Prospect: {lead}
Return JSON: {{'label':'High|Medium|Low','reason':'one-sentence reason'}}"""

    model = os.getenv('GEMINI_MODEL', 'gemini-1.5-pro')
    genai.configure(api_key=GEMINI_API_KEY)
    response = genai.generate_text(model=model, prompt=prompt, max_output_tokens=200)
    text = response.text.strip()
    import json
    try:
        out = json.loads(text)
        label = out.get('label','Low')
        reason = out.get('reason','No reason provided.')
    except Exception:
        t = text.lower()
        if 'high' in t:
            label='High'
        elif 'medium' in t:
            label='Medium'
        else:
            label='Low'
        reason = text.replace('\n',' ')
    return label, reason

def ai_score_for_lead(lead: Dict, offer: Dict) -> Tuple[str, str, int]:
    if USE_GEMINI:
        label, reason = call_gemini(lead, offer)
    else:
        label, reason = call_gemini_stub(lead, offer)
    points = _map_label_to_points(label)
    return label, reason, points
