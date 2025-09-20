# Recruiting Voicemail Engine (Full scaffold)

This expanded repo includes:
- Django backend with placeholder integration modules for Bright Data, Koldinfo, Telnyx, ElevenLabs, OpenAI.
- Celery tasks wired to those modules (still require API keys and final testing).
- Next.js frontend (basic) to view jobs and preview generated scripts.
- Docker Compose and Dockerfiles for development.
- A Word document (usage guide) located at `docs/USAGE.docx`.

**Important**: This project contains scaffolding and example integration code. You must:
- Add real API keys to `.env`.
- Review legal compliance (TCPA, DNC) before running outbound calls.
- Thoroughly test AMD behavior and opt-out handling in a controlled pilot before scaling.

