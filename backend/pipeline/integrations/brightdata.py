"""Placeholder Bright Data integration examples.

This module provides example functions that demonstrate how to:
- query Bright Data / Indeed dataset
- parse and return job rows

**You must replace these placeholders with your actual Bright Data client calls
and implement authentication and paging as needed.**
"""
import os, requests

API_KEY = os.getenv('BRIGHTDATA_API_KEY')

def fetch_recent_jobs(limit=100):
    # PSEUDOCODE - replace with actual BrightData API usage
    # Example returns list of dicts: {"id":"...", "title":"...", "company":"...", "posted_at":"..."}
    # For now, return empty list to avoid accidental calls.
    return []
