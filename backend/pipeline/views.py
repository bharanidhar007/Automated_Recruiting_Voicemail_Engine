from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Job, Contact, Phone
from .serializers import JobSerializer, ContactSerializer, PhoneSerializer
from .tasks import ingest_jobs_task

class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all().order_by('-created_at')
    serializer_class = JobSerializer

class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.all().order_by('-created_at')
    serializer_class = ContactSerializer

class PhoneViewSet(viewsets.ModelViewSet):
    queryset = Phone.objects.all().order_by('-created_at')
    serializer_class = PhoneSerializer

@api_view(['POST'])
def telnyx_webhook(request):
    # Minimal webhook handler; in production verify signature and parse payload carefully.
    data = request.data
    # TODO: handle AMD and call events.
    return Response(status=status.HTTP_200_OK)

@api_view(['POST'])
def trigger_ingest(request):
    ingest_jobs_task.delay()
    return Response({"status":"ingest_triggered"})
