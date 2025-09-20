from django.test import TestCase
from .models import Job

class PipelineSmokeTest(TestCase):
    def test_create_job(self):
        j = Job.objects.create(source_id='t1', title='Dev', company_name='X', posted_at='2020-01-01T00:00Z', raw_payload={})
        self.assertEqual(j.title, 'Dev')
