from django.urls import path
from .views import APIKeyListCreateView, APIKeyDetailView, APIKeyRotateView, APIKeyUsageView, AuditLogView

urlpatterns = [
    path("keys/", APIKeyListCreateView.as_view(), name="api-key-list-create"),
    path("keys/<int:pk>/", APIKeyDetailView.as_view(), name="api-key-detail"),
    path("keys/<int:pk>/rotate/", APIKeyRotateView.as_view(), name="api-key-rotate"),
    path("keys/<int:pk>/usage/", APIKeyUsageView.as_view(), name="api-key-usage"),
    path("audit-logs/", AuditLogView.as_view(), name="audit-logs"),
]
