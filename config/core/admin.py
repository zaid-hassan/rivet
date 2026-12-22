# core/admin.py
from django.contrib import admin
from .models import ConsultationLead


@admin.register(ConsultationLead)
class ConsultationLeadAdmin(admin.ModelAdmin):
    list_display = (
        'business_name',
        'full_name',
        'phone_number',
        'selling_status',
        'interested_marketplace',
        'stage',
        'created_at',
    )
    list_filter = ('stage', 'selling_status', 'interested_marketplace', 'created_at')
    search_fields = ('full_name', 'business_name', 'phone_number', 'message')
    list_editable = ('stage',)
    readonly_fields = ('created_at',)