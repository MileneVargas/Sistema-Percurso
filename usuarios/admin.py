from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Extra', {'fields': ('cpf', 'role')})
    )
    list_display = ('username', 'cpf', 'email', 'role', 'is_active')
    search_fields =('username','cpf','email ')
