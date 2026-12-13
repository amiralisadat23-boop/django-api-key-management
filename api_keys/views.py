from django.utils import timezone
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import APIKey, APIUsageLog, AuditLog
from .serializers import APIKeyCreateSerializer, APIKeySerializer, UsageLogSerializer, AuditLogSerializer

class APIKeyListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        return Response(APIKeySerializer(APIKey.objects.filter(user=request.user), many=True).data)
    def post(self, request):
        serializer = APIKeyCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        key, raw = APIKey.issue(user=request.user, **serializer.validated_data)
        AuditLog.objects.create(user=request.user, api_key=key, action="created")
        data = APIKeySerializer(key).data
        data["secret"] = raw  # shown only once
        return Response(data, status=status.HTTP_201_CREATED)

class APIKeyDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def delete(self, request, pk):
        key = generics.get_object_or_404(APIKey, pk=pk, user=request.user)
        key.revoked_at = timezone.now()
        key.save(update_fields=["revoked_at"])
        AuditLog.objects.create(user=request.user, api_key=key, action="revoked")
        return Response(status=status.HTTP_204_NO_CONTENT)

class APIKeyRotateView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request, pk):
        old = generics.get_object_or_404(APIKey, pk=pk, user=request.user)
        old.revoked_at = timezone.now()
        old.save(update_fields=["revoked_at"])
        new, raw = APIKey.issue(user=request.user, name=old.name, scopes=old.scopes, monthly_limit=old.monthly_limit, expires_at=old.expires_at)
        AuditLog.objects.create(user=request.user, api_key=old, action="rotated", metadata={"replacement_id": new.id})
        data = APIKeySerializer(new).data
        data["secret"] = raw
        return Response(data, status=status.HTTP_201_CREATED)

class APIKeyUsageView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request, pk):
        key = generics.get_object_or_404(APIKey, pk=pk, user=request.user)
        return Response(UsageLogSerializer(key.usage_logs.all()[:100], many=True).data)

class AuditLogView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        return Response(AuditLogSerializer(AuditLog.objects.filter(user=request.user)[:200], many=True).data)
