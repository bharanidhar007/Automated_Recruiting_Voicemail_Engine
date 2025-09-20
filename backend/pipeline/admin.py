from django.contrib import admin
from .models import Job, Contact, Phone, Script, AudioAsset, CallRecord

admin.site.register(Job)
admin.site.register(Contact)
admin.site.register(Phone)
admin.site.register(Script)
admin.site.register(AudioAsset)
admin.site.register(CallRecord)
