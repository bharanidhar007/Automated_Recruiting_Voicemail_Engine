from celery import shared_task
from django.utils import timezone
from .models import Job, Contact, Phone, Script, AudioAsset, CallRecord
from .integrations import brightdata, koldinfo, openai_client, elevenlabs, telnyx_client
from django.conf import settings
import time

@shared_task
def ingest_jobs_task():
    # Fetch from Bright Data (placeholder)
    jobs = brightdata.fetch_recent_jobs(limit=100)
    created = []
    for row in jobs:
        j, _ = Job.objects.get_or_create(
            source_id=row.get('id') or f"bd-{int(time.time())}",
            defaults={
                'title': row.get('title','Unknown'),
                'company_name': row.get('company','Unknown'),
                'posted_at': row.get('posted_at', timezone.now()),
                'raw_payload': row
            }
        )
        created.append(j.id)
    # For demo: create a sample job if none
    if not created:
        j, _ = Job.objects.get_or_create(
            source_id=f"sample-{int(time.time())}",
            defaults={
                'title': 'Senior Backend Engineer',
                'company_name': 'Acme Corp',
                'posted_at': timezone.now(),
                'raw_payload': {'sample': True}
            }
        )
        created.append(j.id)
    # Enqueue process for each
    for jid in created:
        process_job.delay(jid)
    return {'created': len(created)}

@shared_task
def process_job(job_id):
    job = Job.objects.get(id=job_id)
    manager_title = 'Director of Engineering' if 'engineer' in job.title.lower() else 'Hiring Manager'
    resolve_contacts.delay(job.id, manager_title)
    job.processed = True
    job.save()

@shared_task
def resolve_contacts(job_id, manager_title):
    job = Job.objects.get(id=job_id)
    # Use koldinfo or people-resolver to find likely contacts
    persons = koldinfo.lookup_person_by_company_and_title(job.company_name, manager_title, limit=3)
    # If none found, create a mock contact for demo
    if not persons:
        c = Contact.objects.create(job=job, first_name='Alex', last_name='Taylor', title=manager_title, enrichment={'mock': True})
        enrich_phone.delay(c.id)
        return
    for p in persons:
        c = Contact.objects.create(job=job, first_name=p.get('first_name'), last_name=p.get('last_name'), title=p.get('title'), enrichment=p)
        enrich_phone.delay(c.id)

@shared_task
def enrich_phone(contact_id):
    contact = Contact.objects.get(id=contact_id)
    phones = koldinfo.lookup_phones_for_person(contact.enrichment.get('id') if contact.enrichment else None)
    # For demo fallback
    if not phones:
        p = Phone.objects.create(contact=contact, e164=settings.DEFAULT_FROM_NUMBER, phone_type='landline', lookup_json={'mock': True}, validated=True)
        generate_script.delay(contact.id)
        return
    for ph in phones:
        phone = Phone.objects.create(contact=contact, e164=ph.get('phone'), phone_type=ph.get('type'), lookup_json=ph)
        # validate via Telnyx
        lookup = telnyx_client.lookup_number(phone.e164)
        phone.lookup_json = lookup
        phone.validated = lookup.get('valid', False)
        phone.phone_type = lookup.get('line_type', phone.phone_type)
        phone.save()
        if phone.validated and phone.phone_type == 'landline':
            generate_script.delay(contact.id)

@shared_task
def generate_script(contact_id):
    contact = Contact.objects.get(id=contact_id)
    job = contact.job
    value_prop = 'we source senior backend engineers in 4 weeks'
    callback = settings.CALLER_CALLBACK_NUMBER if hasattr(settings,'CALLER_CALLBACK_NUMBER') else settings.DEFAULT_FROM_NUMBER
    text = openai_client.generate_voicemail_script(contact.first_name, job.company_name, job.title, value_prop, callback)
    script = Script.objects.create(contact=contact, job=job, text=text, metadata={'value_prop': value_prop})
    synthesize_audio.delay(script.id)

@shared_task
def synthesize_audio(script_id):
    script = Script.objects.get(id=script_id)
    # Optimize by using short dynamic inserts; for demo we send whole script
    audio_url = elevenlabs.synthesize_text_to_speech(script.text)
    audio = AudioAsset.objects.create(script=script, s3_url=audio_url, duration=20.0, cost_credits=0.0)
    place_call.delay(audio.id, script.contact.id, script.job.id)

@shared_task
def place_call(audio_id, contact_id, job_id):
    audio = AudioAsset.objects.get(id=audio_id)
    contact = Contact.objects.get(id=contact_id)
    # choose phone
    phone = contact.phone_set.filter(validated=True).first()
    from_number = settings.DEFAULT_FROM_NUMBER
    webhook = 'https://your.domain/api/telnyx/webhook/'
    resp = telnyx_client.place_call_to_voicemail(from_number, phone.e164 if phone else contact.job.company_name, audio.s3_url, webhook)
    call = CallRecord.objects.create(contact=contact, phone=phone, audio=audio, telnyx_call_id=resp.get('id') or resp.get('mock_call_id'), status='placed')
    return {'call_id': call.id}
