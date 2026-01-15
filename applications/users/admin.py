# django
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

# local
from applications.users.models import (
    User,
    Area,
    Company,
    Sponsor,
    OperatorSupervisor,
    Guard,
)


class UserAdmin(UserAdmin):
    fieldsets = (
        ("Usuario", {"fields": ("username", "password")}),
        (
            "Informacion del usuario",
            {
                "fields": (
                    "first_name",
                    "last_name",
                    "middle_name",
                    "email",
                    "avatar",
                    "role",
                    "state",
                    "area",
                    "guard",
                    "phone",
                )
            },
        ),
        (
            "Permisos",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
    )
    search_fields = ("username", "email", "last_name", "first_name")

    # Agrega aquí los campos para la vista de lista
    list_display = (
        "username",
        "guard",
        # "email",
        "first_name",
        "last_name",
        "role",
        "is_active",
    )
    list_filter = (
        "role",
        "is_staff",
        "is_active",
    )  # Opcional, para filtros en la barra lateral


admin.site.register(User, UserAdmin)
admin.site.register(Area)
admin.site.register(Company)
admin.site.register(Sponsor)
admin.site.register(OperatorSupervisor)
admin.site.register(Guard)
