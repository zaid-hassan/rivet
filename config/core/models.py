from django.db import models

# Create your models here.
# core/models.py
from django.db import models


class ConsultationLead(models.Model):
    STATUS_CHOICES = [
        ('new_seller', 'New to E-commerce (Have products, need setup)'),
        ('existing_seller', 'Already Selling Online (Need better management & growth)'),
        ('brand_manufacturer', 'Manufacturer / Brand Owner exploring online channels'),
    ]

    MARKETPLACE_CHOICES = [
        ('multi_channel', 'Multi-Channel Strategy (Recommended)'),
        ('amazon', 'Amazon'),
        ('flipkart', 'Flipkart'),
        ('meesho', 'Meesho'),
        ('myntra', 'Myntra'),
        ('jiomart', 'JioMart'),
        ('shopify', 'Shopify D2C Store'),
    ]

    LEAD_STAGE_CHOICES = [
        ('new', 'New Inquiry'),
        ('contacted', 'Contacted'),
        ('audit_scheduled', 'Audit Scheduled'),
        ('onboarded', 'Onboarded'),
        ('closed', 'Closed / Not a Fit'),
    ]

    full_name = models.CharField(max_length=120)
    business_name = models.CharField(max_length=150)
    phone_number = models.CharField(max_length=25)
    selling_status = models.CharField(max_length=40, choices=STATUS_CHOICES, default='new_seller')
    interested_marketplace = models.CharField(max_length=40, choices=MARKETPLACE_CHOICES, default='multi_channel')
    message = models.TextField(blank=True)
    stage = models.CharField(max_length=25, choices=LEAD_STAGE_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Consultation Lead'
        verbose_name_plural = 'Consultation Leads'

    def __str__(self):
        return f"{self.business_name} — {self.full_name} ({self.get_interested_marketplace_display()})"