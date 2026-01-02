from django.contrib import admin
from src.user.models import Account


class AccountAdmin(admin.ModelAdmin):
    ist_display = ('nickname', 'email', 'first_name', 'last_name')
    search_fields = ('nickname', 'email', 'first_name', 'last_name')
    list_filter = ('is_active', 'created_at', 'gender')

admin.site.register(Account, AccountAdmin)