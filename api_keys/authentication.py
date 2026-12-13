from django.utils import timezone
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from .models import APIKey

class APIKeyPrincipal:
    is_authenticated = True
    is_anonymous = False
    def __init__(self, api_key):
        self.api_key = api_key
        self.pk = api_key.user_id
        self.id = api_key.user_id
        self.username = api_key.user.get_username()
        self.is_staff = api_key.user.is_staff
        self.is_superuser = api_key.user.is_superuser
        self._user = api_key.user
    def __getattr__(self, name):
        return getattr(self._user, name)

class APIKeyAuthentication(BaseAuthentication):
    def authenticate(self, request):
        raw = request.headers.get("X-API-Key")
        if not raw:
            return None
        prefix = raw[:12]
        try:
            key = APIKey.objects.select_related("user").get(prefix=prefix, hashed_key=APIKey.digest(raw))
        except APIKey.DoesNotExist:
            raise AuthenticationFailed("Invalid API key.")
        if not key.active:
            raise AuthenticationFailed("API key is expired or revoked.")
        if key.usage_count >= key.monthly_limit:
            raise AuthenticationFailed("API key usage limit reached.")
        key.usage_count += 1
        key.last_used_at = timezone.now()
        key.save(update_fields=["usage_count", "last_used_at"])
        return APIKeyPrincipal(key), key
    def authenticate_header(self, request):
        return "X-API-Key"
