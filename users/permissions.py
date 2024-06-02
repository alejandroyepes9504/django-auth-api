from rest_framework.permissions import BasePermission


class IsAdmin(BasePermission):
    """Only users with role='admin' can access."""
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "admin"


class IsAdminOrEditor(BasePermission):
    """Admins and editors can access."""
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ("admin", "editor")


class IsOwnerOrAdmin(BasePermission):
    """Object-level: only the owner or an admin can access."""
    def has_object_permission(self, request, view, obj):
        return obj == request.user or request.user.role == "admin"
