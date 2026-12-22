# core/forms.py
from django import forms
from .models import ConsultationLead


class ConsultationLeadForm(forms.ModelForm):
    class Meta:
        model = ConsultationLead
        fields = [
            'full_name',
            'business_name',
            'phone_number',
            'selling_status',
            'interested_marketplace',
            'message',
        ]