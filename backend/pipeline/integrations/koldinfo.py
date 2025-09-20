"""Placeholder for Koldinfo (phone enrichment) integration.

Replace with real API calls. Keep rate-limiting and caching.
"""
import os, requests

API_KEY = os.getenv('KOLDINFO_API_KEY')
BASE_URL = 'https://api.koldinfo.example'  # placeholder

def lookup_person_by_company_and_title(company, title, limit=5):
    # Return list of person dicts: {"first_name","last_name","linkedin_url"}
    return []

def lookup_phones_for_person(person_id):
    # Return list of phone dicts: {"phone":"+1202...", "type":"landline"}
    return []
