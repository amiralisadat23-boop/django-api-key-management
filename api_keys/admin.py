from django.contrib import admin
from .models import APIKey, APIUsageLog, AuditLog
admin.site.register(APIKey)
admin.site.register(APIUsageLog)
admin.site.register(AuditLog)
