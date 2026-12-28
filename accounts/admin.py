from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomerAdmin(UserAdmin):
    list_display = ("username", "email", "first_name", "last_name", "contact_number", "is_staff")
    fieldsets = UserAdmin.fieldsets + (("Contact", {"fields": ("contact_number",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("Contact", {"fields": ("email", "contact_number")}),)
