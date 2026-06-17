from rest_framework.permissions import BasePermission


class IsAdminRole(BasePermission):
    message = "Требуется роль администратора."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_admin_role
        )


class IsManagerOrAdmin(BasePermission):
    message = "Требуется роль менеджера или администратора."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_manager_role
        )


class IsUserRole(BasePermission):
    message = "Требуется авторизация."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_user_role
        )


class IsSelfOrAdmin(BasePermission):

    def has_object_permission(self, request, view, obj):
        return bool(
            request.user
            and request.user.is_authenticated
            and (
                request.user.is_admin_role
                or obj == request.user
            )
        )