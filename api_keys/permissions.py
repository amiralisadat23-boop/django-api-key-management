from rest_framework.permissions import BasePermission

class HasScope(BasePermission):
    required_scope = None
    def has_permission(self, request, view):
        key = request.auth
        required = getattr(view, "required_scope", None)
        if not required or key is None:
            return True
        return required in key.scopes or "*" in key.scopes
