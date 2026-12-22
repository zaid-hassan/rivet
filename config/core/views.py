# core/views.py
from django.conf import settings
from django.core.mail import send_mail
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .forms import ConsultationLeadForm


SERVICES = [
    {
        'num': '01',
        'title': 'Marketplace Account Management',
        'desc': 'Complete management of your seller accounts, account health, daily operations, performance monitoring and marketplace coordination.',
        'tag': 'Daily Operations & Health',
    },
    {
        'num': '02',
        'title': 'Product Listing & Catalog Management',
        'desc': 'Product uploads, SEO-friendly titles, descriptions, keywords, catalog optimization and listing improvements.',
        'tag': 'Search Visibility & Structure',
    },
    {
        'num': '03',
        'title': 'Marketplace Advertising & PPC',
        'desc': 'Campaign planning, sponsored ads, budget monitoring, keyword targeting and advertising optimization.',
        'tag': 'Targeted Ad Spend',
    },
    {
        'num': '04',
        'title': 'Creative & Brand Content',
        'desc': 'Product images, infographics, A+ content, storefront design and brand-focused marketplace creatives.',
        'tag': 'Conversion-Ready Visuals',
    },
    {
        'num': '05',
        'title': 'Order & Inventory Coordination',
        'desc': 'Order monitoring, inventory tracking, fulfillment coordination and operational support.',
        'tag': 'Stock & Dispatch Alignment',
    },
    {
        'num': '06',
        'title': 'Business Analytics & Growth Strategy',
        'desc': 'Sales performance tracking, business reports, marketplace insights and data-driven improvement strategies.',
        'tag': 'Actionable Reporting',
    },
]

PLATFORMS = [
    {
        'id': 'amazon',
        'name': 'Amazon',
        'role': 'Marketplace Management',
        'badge': 'Seller Central & FBA',
        'focus': 'A+ Brand Content, Sponsored Products & Brands, Buy Box hygiene, FBA replenishment planning, and account health protection.',
    },
    {
        'id': 'flipkart',
        'name': 'Flipkart',
        'role': 'Marketplace Management',
        'badge': 'Flipkart Seller Hub',
        'focus': 'Catalog quality scoring, PLA ad campaigns, Flipkart Smart Fulfillment coordination, and seasonal sale readiness.',
    },
    {
        'id': 'meesho',
        'name': 'Meesho',
        'role': 'Marketplace Management',
        'badge': 'High-Volume Value Commerce',
        'focus': 'Competitive catalog pricing architecture, low-return packaging alignment, Next-Day Dispatch (NDD) workflows, and ad boosts.',
    },
    {
        'id': 'myntra',
        'name': 'Myntra',
        'role': 'Marketplace Management',
        'badge': 'Fashion & Lifestyle',
        'focus': 'Strict visual guideline compliance, size-chart accuracy to curb returns, style-level merchandising, and brand store curation.',
    },
    {
        'id': 'jiomart',
        'name': 'JioMart',
        'role': 'Marketplace Management',
        'badge': 'Pan-India Retail Reach',
        'focus': 'Onboarding verification, regional assortment mapping, FMCG & essentials catalog structuring, and order SLA tracking.',
    },
    {
        'id': 'shopify',
        'name': 'Shopify',
        'role': 'Online Store Management',
        'badge': 'Direct-to-Consumer (D2C)',
        'focus': 'Clean storefront merchandising, collection architecture, payment & shipping gateway coordination, and conversion UX.',
    },
]

WORKFLOW_STEPS = [
    ('01', 'Understand Your Business', 'We understand your products, business model, current marketplace presence and growth objectives.'),
    ('02', 'Audit & Strategy', 'We review your existing accounts or identify the right marketplace opportunities for your brand.'),
    ('03', 'Onboarding & Setup', 'We complete authorized account onboarding, define responsibilities and establish the management process.'),
    ('04', 'Manage & Optimize', 'We handle listings, advertising, operations, performance monitoring and ongoing improvements.'),
    ('05', 'Track, Report & Grow', 'You receive regular performance updates, insights and recommendations for the next stage of growth.'),
]


def home(request):
    form = ConsultationLeadForm()
    context = {
        'form': form,
        'services': SERVICES,
        'platforms': PLATFORMS,
        'workflow_steps': WORKFLOW_STEPS,
    }
    return render(request, 'core/index.html', context)


@require_POST
def submit_consultation(request):
    form = ConsultationLeadForm(request.POST)
    if form.is_valid():
        lead = form.save()

        # Notify RIVET inbox
        subject = f"New RIVET Consultation Lead: {lead.business_name} ({lead.full_name})"
        body = (
            f"Name: {lead.full_name}\n"
            f"Business / Brand: {lead.business_name}\n"
            f"Phone: {lead.phone_number}\n"
            f"Current Status: {lead.get_selling_status_display()}\n"
            f"Interested Marketplace: {lead.get_interested_marketplace_display()}\n"
            f"Requirements:\n{lead.message or 'Not specified'}"
        )
        send_mail(
            subject,
            body,
            settings.DEFAULT_FROM_EMAIL,
            ['rivetnextgen@gmail.com'],
            fail_silently=True,
        )

        return JsonResponse({
            'status': 'ok',
            'lead_id': lead.id,
            'full_name': lead.full_name,
            'business_name': lead.business_name,
            'phone_number': lead.phone_number,
            'selling_status_label': lead.get_selling_status_display(),
            'marketplace_label': lead.get_interested_marketplace_display(),
            'message': lead.message,
        })

    return JsonResponse({'status': 'error', 'errors': form.errors}, status=400)