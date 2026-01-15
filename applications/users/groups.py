from rest_framework.permissions import BasePermission


class IsGroupPermitted(BasePermission):
    """
    Permiso que comprueba si el usuario tiene permisos basados en los permisos definidos en los grupos.
    """

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        # Obtén los permisos requeridos para esta vista
        required_permissions = getattr(view, "required_permissions", None)

        if not required_permissions:
            return True  # Si no hay permisos definidos, se permite el acceso.

        # Verifica si el usuario tiene al menos uno de los permisos requeridos
        return request.user.has_perms(required_permissions)
