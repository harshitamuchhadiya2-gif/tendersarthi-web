from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from .models import Service, Tender, Blog, Enquiry, FAQ, WebsiteSetting
from .forms import EnquiryForm

def global_context(request):
    """Context processor providing shared website data across all templates"""
    settings = WebsiteSetting.objects.first()
    if not settings:
        settings = WebsiteSetting(
            company_name="TenderSarthi",
            tagline="Your Complete Tender Solution Partner – From Registration to Final Award",
            phone="+91 84888 79421",
            email="support@tendersarthi.in",
            whatsapp="+918488879421",
            address="Corporate Office: 402 Business Chambers, SG Highway, Ahmedabad, Gujarat - 380015"
        )
        settings.save()
    else:
        updated = False
        if settings.company_name in ['Bidnexa', 'TenderSetu']:
            settings.company_name = "TenderSarthi"
            settings.tagline = "Your Complete Tender Solution Partner – From Registration to Final Award"
            settings.email = "support@tendersarthi.in"
            updated = True
        if "62021" in (settings.phone or "") or "62021" in (settings.whatsapp or "") or "98250" in (settings.phone or "") or "98250" in (settings.whatsapp or ""):
            settings.phone = "+91 84888 79421"
            settings.whatsapp = "+918488879421"
            updated = True
        if updated:
            settings.save()

    # Ensure full services and blogs are populated
    if Service.objects.count() < 7 or Blog.objects.count() < 7:
        seed_sample_data()

    services_nav = Service.objects.filter(is_active=True)
    return {
        'site_settings': settings,
        'nav_services': services_nav,
    }


def home(request):
    """Homepage View"""
    services = Service.objects.filter(is_active=True)
    if services.count() < 7:
        seed_sample_data()
        services = Service.objects.filter(is_active=True)
    latest_tenders = Tender.objects.filter(status__in=['Active Tender', 'Closing Soon']).order_by('closing_date')[:4]
    latest_blogs = Blog.objects.filter(is_published=True).order_by('-published_date')[:3]

    if not latest_tenders.exists():
        seed_sample_data()
        services = Service.objects.filter(is_active=True)
        latest_tenders = Tender.objects.filter(status__in=['Active Tender', 'Closing Soon'])[:4]
        latest_blogs = Blog.objects.filter(is_published=True)[:3]

    context = {
        'services': services,
        'tenders': latest_tenders,
        'blogs': latest_blogs,
    }
    return render(request, 'home.html', context)


def about(request):
    """About Us View"""
    return render(request, 'about.html')


def services_list(request):
    """Services Catalog View"""
    services = Service.objects.filter(is_active=True)
    return render(request, 'services.html', {'services': services})


def service_detail(request, slug):
    """Individual Service Detail View"""
    service = get_object_or_404(Service, slug=slug, is_active=True)
    all_services = Service.objects.filter(is_active=True)
    return render(request, 'service_detail.html', {
        'service': service,
        'all_services': all_services
    })


def tenders_list(request):
    """
    Latest Tenders Portal with Search & Filters (Blueprint Section 4 & 6)
    STRICTLY NO PRICES INVOLVED.
    """
    queryset = Tender.objects.all().order_by('closing_date')

    search_query = request.GET.get('search', '').strip()
    state_filter = request.GET.get('state', '').strip()
    dept_filter = request.GET.get('dept', '').strip()
    category_filter = request.GET.get('category', '').strip()

    if search_query:
        queryset = queryset.filter(
            Q(title__icontains=search_query) |
            Q(tender_number__icontains=search_query) |
            Q(organization__icontains=search_query) |
            Q(department__icontains=search_query) |
            Q(location__icontains=search_query)
        )

    if state_filter and state_filter != 'all':
        queryset = queryset.filter(state__iexact=state_filter)

    if dept_filter and dept_filter != 'all':
        queryset = queryset.filter(organization__icontains=dept_filter)

    if category_filter and category_filter != 'all':
        queryset = queryset.filter(category__iexact=category_filter)

    # Distinct dropdown options
    states = Tender.objects.values_list('state', flat=True).distinct()
    categories = Tender.objects.values_list('category', flat=True).distinct()

    context = {
        'tenders': queryset,
        'states': states,
        'categories': categories,
        'search_query': search_query,
        'selected_state': state_filter,
        'selected_dept': dept_filter,
        'selected_category': category_filter,
    }
    return render(request, 'tenders.html', context)


def blog_list(request):
    """Blog & Insights Articles View"""
    category = request.GET.get('category', 'all')
    if category != 'all':
        blogs = Blog.objects.filter(is_published=True, category__iexact=category)
    else:
        blogs = Blog.objects.filter(is_published=True)

    categories = Blog.objects.filter(is_published=True).values_list('category', flat=True).distinct()
    return render(request, 'blog.html', {
        'blogs': blogs,
        'categories': categories,
        'selected_category': category
    })


def blog_detail(request, slug):
    """Single Blog Post View"""
    blog = get_object_or_404(Blog, slug=slug, is_published=True)
    related = Blog.objects.filter(is_published=True).exclude(id=blog.id)[:3]
    return render(request, 'blog_detail.html', {'blog': blog, 'related': related})


def faq_list(request):
    """FAQ Accordion View"""
    faqs = FAQ.objects.filter(is_active=True).order_by('order', 'id')
    return render(request, 'faq.html', {'faqs': faqs})


def contact(request):
    """Contact & Enquiry Submission View with Form Validation"""
    initial_data = {}
    tender_param = request.GET.get('tender')
    service_param = request.GET.get('service')

    if tender_param:
        initial_data['message'] = f"Hello Tender Consultancy team, I need consultancy and bid preparation assistance regarding Tender Ref ID: {tender_param}."
    if service_param:
        initial_data['service'] = service_param

    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save()
            messages.success(request, "Your enquiry has been received successfully! Our consultant will respond within 24 hours.")
            return redirect('contact_success')
    else:
        form = EnquiryForm(initial=initial_data)

    return render(request, 'contact.html', {'form': form})


def contact_success(request):
    """Enquiry Confirmation Page"""
    return render(request, 'contact_success.html')


def privacy_policy(request):
    return render(request, 'privacy_policy.html')


def terms_and_conditions(request):
    return render(request, 'terms_and_conditions.html')


def seed_sample_data():
    """Populates initial sample database entries with TenderSarthi complete tender solutions"""
    from datetime import date, timedelta

    if Service.objects.count() < 7:
        Service.objects.all().delete()
        Service.objects.bulk_create([
            Service(
                title="Tender Registration Services",
                slug="tender-registration-services",
                short_description="Complete vendor onboarding, digital signatures, and statutory registrations for contractors and suppliers.",
                description="Our fundamental onboarding suite for new and expanding contractors. We handle GeM Portal Registration, E-Tender Portal Registration, State & Central Vendor Registration, Contractor Enlistment (CPWD/PWD/Railways), MSME / Udyam Exemption Certification, Startup Registration Assistance, Class-3 Digital Signature Certificate (DSC) issuance and renewal, PAN & GST Registration Assistance, and Partnership/LLP/Firm Registration Setup.",
                image="https://images.unsplash.com/photo-1450133064473-71024230f91b?auto=format&fit=crop&w=800&q=80"
            ),
            Service(
                title="Tender Searching & Alert Services",
                slug="tender-searching-services",
                short_description="Never miss an eligible bid. Daily intelligent search, tailored alerts, and clause-by-clause eligibility audits.",
                description="Stop losing lucrative contracts to lack of notice. We provide Daily Tender Searching across all state and central portals, Department-Wise and Product-Wise Tender Search, State-Wise Tender Screening (Gujarat, Maharashtra, Rajasthan, Pan-India), Central Government and PSU Bids, Private Corporate Tender Discovery, Instant Tender Alerts & WhatsApp Notifications, Opportunity Shortlisting, Thorough Eligibility Scrutiny, and Official Tender Document Downloads.",
                image="https://images.unsplash.com/photo-1521791136064-7986c2920216?auto=format&fit=crop&w=800&q=80"
            ),
            Service(
                title="Tender Document Preparation & Verification",
                slug="tender-document-services",
                short_description="Zero technical disqualification. Meticulous document arrangement, affidavit drafting, and compliance folders.",
                description="Over 68% of bids fail in technical evaluation due to minor documentation oversights. We provide complete Tender Document Preparation, Pre-Submission Document Verification, Folder Arrangement as per RFP sequence, Technical Bid Documentation, Financial Bid and BOQ Structuring, EMD Calculation & Exemption Documentation, Tender Fee Processing, Experience Certificate Assistance, Non-Blacklisting Affidavit Drafting, Solvency & Turnover Declarations, and Mandatory Eligibility Checklists.",
                image="https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?auto=format&fit=crop&w=800&q=80"
            ),
            Service(
                title="Online Tender Bidding & Submission",
                slug="tender-bidding-services",
                short_description="Expert portal filling, cryptographic token signing, and monitored technical envelope upload.",
                description="Our core bidding execution service. We manage Online Tender Filling on Gujarat nProcure, CPPP, AMC, Railways IREPS, and Defence portals. Includes Technical Bid Envelope Encryption, Financial Bid & BOQ Upload, EMD & Tender Fee Payment Verification, Controlled Final Submission, Corrigendum Tracking, Permitted Bid Modification/Withdrawal, Live Reverse Auction (RA) Participation, L1 Bid Evaluation, and Timely Bid Submission Receipts.",
                image="https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=800&q=80"
            ),
            Service(
                title="GeM Portal Complete Solutions",
                slug="gem-portal-services",
                short_description="End-to-end Government e-Marketplace support: OEM brand pairing, product listings, bids, and order management.",
                description="Comprehensive GeM 4.0 marketplace management for sellers and manufacturers. Includes Primary & Secondary Seller Registration, OEM Brand Registration & Trademark Verification, Bulk Product & Service Catalogue Upload, Product Pricing Analysis, Direct Purchase & L1 Cart Support, GeM Custom Bid & BOQ Participation, Reverse Auction (RA) Strategy, Post-Order Management, GeM Invoicing, and Annual Vendor Assessment Renewals.",
                image="https://images.unsplash.com/photo-1554224155-8d04cb21cd6c?auto=format&fit=crop&w=800&q=80"
            ),
            Service(
                title="After Tender Submission Services",
                slug="after-tender-submission-services",
                short_description="Complete support post-upload: bid status tracking, technical queries reply, and award agreement signing.",
                description="Most consultants stop after bid upload, but we stay with you until contract execution. Includes Live Tender Status Tracking, Technical Evaluation Stage Monitoring, Financial Bid Opening Tracking, Representation & Reply to Department Clarifications/Queries, Document Resubmission Support, Corrigendum Verification, Letter of Acceptance (LOA) Assistance, Work Order Formalization, Contract Agreement Vetting, and Performance Bank Guarantee (PBG) Documentation.",
                image="https://images.unsplash.com/photo-1551836022-d5d88e9218df?auto=format&fit=crop&w=800&q=80"
            ),
            Service(
                title="Specialized Procurement Advisory & Strategy",
                slug="special-consultancy-services",
                short_description="Strategic competitive intelligence, risk mitigation, L1 pricing formulations, and joint venture consulting.",
                description="High-level corporate bidding advisory for contractors targeting high-value public works. Includes Tender Risk Analysis, Competitor Historical Price Analysis, L1 Bidding Strategy, Technical Disqualification Reason Root-Cause Analysis, Department Vendor Enlistment Advisory, Joint Venture & Consortium Agreement Drafting, Pre-Bid Query Representation, and Long-Term Public Procurement Growth Planning.",
                image="https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=800&q=80"
            ),
        ])

    if not Tender.objects.exists():
        today = date.today()
        Tender.objects.bulk_create([
            Tender(
                tender_number="AMC/ENG/2026/7821",
                title="Comprehensive Road Resurfacing and Stormwater Drainage Construction",
                department="Engineering Department",
                organization="Ahmedabad Municipal Corporation (AMC)",
                state="Gujarat",
                location="Ahmedabad (Navrangpura & SG Highway)",
                category="Works",
                published_date=today - timedelta(days=4),
                closing_date=today + timedelta(days=14),
                description="Civil construction, micro-surfacing, bituminous macadam laying, and RCC stormwater drain construction for West Zone Ahmedabad.",
                requirements="Class-AA Contractor Registration with Gujarat R&B / AMC\nSolvency Certificate from Nationalized/Scheduled Bank\nValid GST, EPF, and ESIC registrations\nPrior completion certificate for municipal road works",
                official_url="https://ahmedabadcity.gov.in",
                status="Active Tender"
            ),
            Tender(
                tender_number="GEM/2026/B/91402",
                title="Supply, Installation & Maintenance of Smart Interactive Panels for Schools",
                department="Education Department",
                organization="Gujarat Council of School Education (GCSE)",
                state="Gujarat",
                location="Gandhinagar & Ahmedabad",
                category="Goods",
                published_date=today - timedelta(days=6),
                closing_date=today + timedelta(days=11),
                description="Supply of 75-inch 4K UHD Interactive Flat Panels, digital teaching devices, and 3-year onsite warranty across secondary schools.",
                requirements="OEM Authorization Letter (MAF) specific to this tender\nBIS, CE, and RoHS certifications for display hardware\nMSME / Startup exemption applicable for annual turnover & prior experience",
                official_url="https://gem.gov.in",
                status="Active Tender"
            ),
            Tender(
                tender_number="WR/ADI/ENG/2026/410",
                title="Mechanized Cleaning & Comprehensive Facility Management of Railway Station",
                department="Commercial & Operating Division",
                organization="Western Railway (Ahmedabad Division)",
                state="Gujarat",
                location="Ahmedabad & Sabarmati",
                category="Services",
                published_date=today - timedelta(days=9),
                closing_date=today + timedelta(days=8),
                description="Round-the-clock mechanized housekeeping, concourse sanitization, platform maintenance, and waste management at Ahmedabad Junction.",
                requirements="Proven experience in mechanized cleaning for A-category railway stations or airport terminals\nISO 9001 and ISO 14001 certification\nLabor license compliance and verified PF/ESIC chalans",
                official_url="https://ireps.gov.in",
                status="Active Tender"
            ),
            Tender(
                tender_number="NHM/GUJ/LAB/2026/195",
                title="Supply of Automated Clinical Biochemistry Analyzers and Diagnostic Reagents",
                department="Medical & Health Services",
                organization="National Health Mission (NHM Gujarat)",
                state="Gujarat",
                location="Ahmedabad",
                category="Goods",
                published_date=today - timedelta(days=12),
                closing_date=today + timedelta(days=3),
                description="Procurement of fully automated clinical chemistry analyzers and closed-system diagnostic reagent kits for district health laboratories.",
                requirements="Drug Manufacturing/Import License from CDSCO\nUSFDA or European CE quality validation\nThree-year rate contract commitment with cold-chain delivery capability",
                official_url="https://gujarat.procure247.com",
                status="Closing Soon"
            ),
        ])

    # Refresh FAQ to use TenderSarthi
    FAQ.objects.all().delete()
    FAQ.objects.bulk_create([
        FAQ(
            order=1,
            question="What complete support does TenderSarthi provide from tender search to final award?",
            answer="TenderSarthi is your complete tender solution partner. We assist you right from vendor registration (GeM, nProcure, CPWD), daily tender search and eligibility scrutiny, document preparation (BOQ, affidavits, technical compliance), online portal bidding, through to post-submission tracking, department query replies, and final Work Order/LOA documentation."
        ),
        FAQ(
            order=2,
            question="How can older contractors or small business owners who are not computer-savvy work with us?",
            answer="We make tender participation completely effortless and accessible for everyone. You do not need to struggle with complex portals or software. Simply share your documents via WhatsApp or visit our office. Our dedicated senior advisors personally guide you on phone and WhatsApp from 10:00 AM to 6:00 PM, with 24-hour message responsiveness."
        ),
        FAQ(
            order=3,
            question="How do you ensure zero technical disqualification in government bids?",
            answer="Over 68% of bidders are rejected before financial bids are opened due to minor clerical errors—like incorrect affidavit wordings, unverified CA certificates, or expired DSC tokens. At TenderSarthi, every bidding dossier undergoes a rigorous multi-tier checklist audit against the tender NIT/RFP criteria before electronic submission."
        ),
        FAQ(
            order=4,
            question="Can MSMEs and new Startups claim EMD and Tender Fee exemptions?",
            answer="Yes. Eligible MSMEs registered under Udyam and DPIIT-recognized Startups are entitled to EMD and tender fee exemptions under the Public Procurement Policy. We verify your NIC codes, draft the mandatory Bid Securing Declarations, and file legitimate exemption certificates."
        ),
        FAQ(
            order=5,
            question="Which government procurement portals do you support?",
            answer="We support all major state and central platforms across India, including GeM (Government e-Marketplace), Gujarat nProcure, CPPP (Central Public Procurement Portal), AMC (Ahmedabad Municipal Corporation), Indian Railways IREPS, MSTC, BHEL, and Defence e-procurement portals."
        ),
    ])

    if Blog.objects.count() < 7:
        Blog.objects.all().delete()
        Blog.objects.bulk_create([
            Blog(
                title="GeM 4.0 Portal Complete Guide: Registration, Catalogue & L1 Bidding",
                slug="gem-portal-complete-guide",
                category="GeM Portal",
                author="Tender Sarthi Editorial Desk",
                short_description="Step-by-step guide to GeM Seller Registration, OEM brand approval, product listing, and winning L1/BOQ bids.",
                content="The Government e-Marketplace (GeM 4.0) is India's largest public procurement portal for central and state ministries. To succeed on GeM, businesses must complete seller registration with PAN, GST, and Udyam, upload accurate product/service catalogues, and track custom bids and Reverse Auctions (RA). Tender Sarthi handles end-to-end GeM onboarding, vendor assessment, and bid participation.",
                image="https://images.unsplash.com/photo-1554224155-8d04cb21cd6c?auto=format&fit=crop&w=900&q=80"
            ),
            Blog(
                title="Gujarat nProcure E-Tendering Guide for Contractors & Suppliers",
                slug="gujarat-nprocure-etendering-guide",
                category="State Portals",
                author="Tender Sarthi Editorial Desk",
                short_description="How to participate in Gujarat R&B, GWSSB, Irrigation, and state department tenders on tender.nprocure.com.",
                content="Gujarat nProcure (tender.nprocure.com) hosts thousands of civil, electrical, water supply, and infrastructure tenders across Gujarat. Participation requires a valid Class-3 Digital Signature Certificate (DSC), proper envelope encryption, and strict compliance with NIT conditions. Our team manages daily nProcure tender alerts, BOQ filling, and error-free online submission.",
                image="https://images.unsplash.com/photo-1521791136064-7986c2920216?auto=format&fit=crop&w=900&q=80"
            ),
            Blog(
                title="CPPP (eProcure.gov.in) Central Government Tenders: Complete Process",
                slug="cppp-eprocure-central-tenders-guide",
                category="Central Portals",
                author="Tender Sarthi Editorial Desk",
                short_description="Navigate Central Public Procurement Portal (CPPP) tenders for CPWD, Defence, AIIMS, and NHAI.",
                content="The Central Public Procurement Portal (eprocure.gov.in/cppp/) is the primary gateway for Union Ministry, CPWD, Defence, and National Highway tenders. Bidders must pay close attention to technical eligibility criteria, turnover certificates with CA UDIN, and EMD exemptions. Tender Sarthi ensures your CPPP bid dossier is 100% compliant before upload.",
                image="https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=900&q=80"
            ),
            Blog(
                title="AMC (Ahmedabad Municipal Corporation) & Civic Tenders Roadmap",
                slug="amc-ahmedabad-civic-tenders-guide",
                category="Municipal Tenders",
                author="Tender Sarthi Editorial Desk",
                short_description="Everything contractors need to know about AMC road, drainage, smart city, and municipal supply tenders.",
                content="Ahmedabad Municipal Corporation (AMC) floats high-value tenders for road resurfacing, stormwater drainage, horticulture, and urban infrastructure. Winning AMC tenders requires accurate experience certificates, solvency documentation, and timely pre-bid clarifications. Tender Sarthi provides dedicated support for local Ahmedabad contractors.",
                image="https://images.unsplash.com/photo-1541888946425-d0fbb186c5f8?auto=format&fit=crop&w=900&q=80"
            ),
            Blog(
                title="IREPS Indian Railways & MSTC PSU E-Auctions: How to Bid",
                slug="ireps-railways-mstc-psu-tenders-guide",
                category="Railways & PSU",
                author="Tender Sarthi Editorial Desk",
                short_description="A practical guide to Indian Railways (IREPS) works/supply tenders and MSTC public sector e-auctions.",
                content="Indian Railways (ireps.gov.in) and MSTC (mstcindia.co.in) conduct specialized e-tenders and e-auctions for rolling stock, signaling, ONGC/IOCL/NTPC contracts, and scrap disposal. Both portals require specific vendor registration and DSC mapping. Tender Sarthi helps you register, verify eligibility, and participate in live auctions.",
                image="https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?auto=format&fit=crop&w=900&q=80"
            ),
            Blog(
                title="Top 7 Common Mistakes in Tender Bidding & How to Avoid Them",
                slug="common-mistakes-tender-bidding",
                category="Documentation",
                author="Tender Sarthi Editorial Desk",
                short_description="Learn why most tender submissions fail at the preliminary stage and how strict compliance checks protect your bid.",
                content="Common errors observed by procurement evaluation committees include: unnotarized non-blacklisting affidavits, expired bank solvency certificates, submitting financial rates inside the technical envelope, and incomplete work completion certificates. Tender Sarthi's multi-tier checklist audit eliminates these pitfalls before submission.",
                image="https://images.unsplash.com/photo-1450133064473-71024230f91b?auto=format&fit=crop&w=900&q=80"
            ),
            Blog(
                title="MSME / Udyam EMD Exemptions & Bid Security Rules in Government Tenders",
                slug="emd-exemptions-bg-clauses-msme",
                category="Compliance",
                author="Tender Sarthi Editorial Desk",
                short_description="Learn how small enterprises can claim legitimate Earnest Money Deposit waivers without risking disqualification.",
                content="Under the Public Procurement Policy for Micro and Small Enterprises (MSEs), registered MSMEs with valid Udyam certificates are entitled to EMD waivers in most central and state tenders. However, NIC codes must match the tender scope. Tender Sarthi verifies your Udyam alignment before every bid.",
                image="https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=900&q=80"
            ),
        ])
