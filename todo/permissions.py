from rest_framework.permissions import BasePermission


class IsOwnerOrAdmin(BasePermission):
    def has_object_permission(self, request, view, obj):
        user = request.user
        return obj.user_id == user.id or getattr(user, "is_admin_role", False) or user.is_staff


class CanManageTasks(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and (getattr(user, "is_admin_role", False) or getattr(user, "is_manager_role", False))
        )


class IsAuthenticatedReadOnlyOrManagerAdmin(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if request.method in ("GET", "HEAD", "OPTIONS"):
            return True
        return bool(getattr(user, "is_admin_role", False) or getattr(user, "is_manager_role", False))
