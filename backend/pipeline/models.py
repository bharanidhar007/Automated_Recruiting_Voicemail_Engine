from django.db import models

class Job(models.Model):
    source_id = models.CharField(max_length=128, unique=True)
    title = models.CharField(max_length=256)
    company_name = models.CharField(max_length=256)
    posted_at = models.DateTimeField()
    raw_payload = models.JSONField()
    processed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

class Contact(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=128, null=True)
    last_name = models.CharField(max_length=128, null=True)
    title = models.CharField(max_length=256, null=True)
    enrichment = models.JSONField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Phone(models.Model):
    contact = models.ForeignKey(Contact, on_delete=models.CASCADE)
    e164 = models.CharField(max_length=32, db_index=True)
    phone_type = models.CharField(max_length=32)  # landline/mobile
    lookup_json = models.JSONField(null=True)
    validated = models.BooleanField(default=False)

class Script(models.Model):
    contact = models.ForeignKey(Contact, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    text = models.TextField()
    metadata = models.JSONField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)

class AudioAsset(models.Model):
    script = models.ForeignKey(Script, on_delete=models.CASCADE)
    s3_url = models.TextField()
    duration = models.FloatField(null=True)
    cost_credits = models.FloatField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)

class CallRecord(models.Model):
    contact = models.ForeignKey(Contact, on_delete=models.SET_NULL, null=True)
    phone = models.ForeignKey(Phone, on_delete=models.SET_NULL, null=True)
    audio = models.ForeignKey(AudioAsset, on_delete=models.SET_NULL, null=True)
    telnyx_call_id = models.CharField(max_length=128, null=True)
    status = models.CharField(max_length=64, null=True)
    amd_result = models.JSONField(null=True)
    recording_url = models.TextField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
