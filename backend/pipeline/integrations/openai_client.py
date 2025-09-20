"""OpenAI helper (text generation) - example using requests to OpenAI's Chat Completions.
Replace endpoint and payload with the current OpenAI API if different.
"""
import os, requests
OPENAI_KEY = os.getenv('OPENAI_API_KEY')
OPENAI_URL = 'https://api.openai.com/v1/chat/completions'

def generate_voicemail_script(first_name, company, role, value_prop, callback_number):
    prompt = f"""You are a concise voicemail copywriter. Create one short voicemail (max 40 words) using:
first_name: {first_name}
company: {company}
role: {role}
value_prop: {value_prop}
callback: {callback_number}
Include opt-out text: 'To opt out, reply STOP.' Output ONLY the script text."""
    headers = {
        'Authorization': f'Bearer {OPENAI_KEY}',
        'Content-Type': 'application/json'
    }
    data = {
        'model': 'gpt-4o-mini',  # placeholder - change as needed
        'messages': [
            {'role':'system','content':'You are a helpful voice copywriter.'},
            {'role':'user','content': prompt}
        ],
        'max_tokens': 120,
        'temperature': 0.3,
    }
    if not OPENAI_KEY:
        # safe fallback for demo
        return f"Hi {first_name}, this is Raj from TalentCo about the {role} at {company}. Call me at {callback_number}. To opt out, reply STOP."
    r = requests.post(OPENAI_URL, headers=headers, json=data, timeout=15)
    r.raise_for_status()
    resp = r.json()
    # NOTE: parsing will depend on the response shape; adjust accordingly
    text = resp['choices'][0]['message']['content'].strip()
    return text
