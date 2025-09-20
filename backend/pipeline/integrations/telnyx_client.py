"""Telnyx integration (lookup, call placing) - example code.

You must replace placeholders with your Telnyx account info and use their official SDK or REST endpoints.
"""
import os, requests

TELNYX_KEY = os.getenv('TELNYX_API_KEY')
BASE_URL = 'https://api.telnyx.com/v2'

def lookup_number(e164):
    if not TELNYX_KEY:
        return {'valid': False, 'line_type': 'unknown'}
    headers = {'Authorization': f'Bearer {TELNYX_KEY}'}
    # Example Telnyx Lookup endpoint
    r = requests.get(f'{BASE_URL}/phone_number/validate?number={e164}', headers=headers, timeout=10)
    if r.status_code != 200:
        return {'valid': False, 'line_type': 'unknown'}
    return r.json()

def place_call_to_voicemail(from_number, to_number, audio_url, webhook_url):
    if not TELNYX_KEY:
        return {'error':'no_key', 'mock_call_id': 'mock-123'}
    headers = {'Authorization': f'Bearer {TELNYX_KEY}', 'Content-Type': 'application/json'}
    payload = {
        'from': from_number,
        'to': to_number,
        'connection_id': '',  # fill if needed
        'webhook_url': webhook_url,
        'audio_url': audio_url,
        'amd': True
    }
    r = requests.post(f'{BASE_URL}/calls', headers=headers, json=payload, timeout=15)
    r.raise_for_status()
    return r.json()
