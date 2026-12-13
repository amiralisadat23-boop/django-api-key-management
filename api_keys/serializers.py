from rest_framework import serializers
from .models import APIKey, APIUsageLog, AuditLog

class APIKeyCreateSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    scopes = serializers.ListField(child=serializers.CharField(max_length=80), required=False, default=list)
    monthly_limit = serializers.IntegerField(min_value=1, max_value=10_000_000, default=10000)
    expires_at = serializers.DateTimeField(required=False, allow_null=True)

class APIKeySerializer(serializers.ModelSerializer):
    class Meta:
        model = APIKey
        fields = ["id","name","prefix","scopes","monthly_limit","usage_count","expires_at","revoked_at","created_at","last_used_at"]
        read_only_fields = fields

class UsageLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = APIUsageLog
        fields = ["id","method","path","status_code","created_at"]

class AuditLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditLog
        fields = ["id","action","metadata","created_at"]
