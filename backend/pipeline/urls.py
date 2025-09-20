from django.urls import path, include
from rest_framework import routers
from .views import JobViewSet, ContactViewSet, PhoneViewSet, telnyx_webhook, trigger_ingest

router = routers.DefaultRouter()
router.register(r'jobs', JobViewSet)
router.register(r'contacts', ContactViewSet)
router.register(r'phones', PhoneViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('telnyx/webhook/', telnyx_webhook, name='telnyx-webhook'),
    path('ingest/trigger/', trigger_ingest, name='trigger-ingest'),
]
