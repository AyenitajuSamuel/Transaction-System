from django.contrib import admin
from .models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'name', 'phone_number', 'email', 'transaction_date', 'status')
    search_fields = ('transaction_id', 'name', 'phone_number', 'email')
