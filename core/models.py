from django.db import models
from django.utils.text import slugify

class Service(models.Model):
    """Consultancy Services Model (Blueprint Section 9)"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    short_description = models.TextField()
    description = models.TextField()
    image = models.CharField(max_length=500, blank=True, help_text="Image URL or media path")
    icon = models.CharField(max_length=100, default="document", help_text="Icon identifier")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['id']


class Tender(models.Model):
    """
    Verified Tender Listings Model (Blueprint Section 9)
    NOTE: In strict accordance with client requirement, NO PRICE or TENDER VALUE is stored or displayed.
    """
    STATUS_CHOICES = [
        ('Active Tender', 'Active Tender'),
        ('Closing Soon', 'Closing Soon'),
        ('Under Evaluation', 'Under Evaluation'),
        ('Closed', 'Closed'),
    ]

    CATEGORY_CHOICES = [
        ('Goods', 'Goods & Supplies'),
        ('Works', 'Civil & Works'),
        ('Services', 'Services & Operations'),
    ]

    title = models.CharField(max_length=300)
    tender_number = models.CharField(max_length=100, unique=True, verbose_name="Reference ID / Tender Number")
    department = models.CharField(max_length=200, verbose_name="Issuing Department")
    organization = models.CharField(max_length=200, verbose_name="Issuing Organization")
    state = models.CharField(max_length=100)
    location = models.CharField(max_length=150, verbose_name="City / District")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Goods')
    published_date = models.DateField()
    closing_date = models.DateField(verbose_name="Submission Deadline")
    description = models.TextField(verbose_name="Scope & Summary")
    official_url = models.URLField(max_length=500, verbose_name="Official Portal Source URL")
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Active Tender')
    requirements = models.TextField(blank=True, help_text="Line-separated eligibility requirements")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.tender_number} - {self.title}"

    def requirements_list(self):
        """Splits requirements text into list for template rendering"""
        if self.requirements:
            return [r.strip() for r in self.requirements.split("\n") if r.strip()]
        return []

    class Meta:
        ordering = ['closing_date']


class Blog(models.Model):
    """Blog & Insights Model (Blueprint Section 9)"""
    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=250, unique=True, blank=True)
    category = models.CharField(max_length=100, default='Government Tenders')
    image = models.CharField(max_length=500, blank=True)
    short_description = models.TextField()
    content = models.TextField()
    author = models.CharField(max_length=100, default='TenderSetu Editorial Desk')
    published_date = models.DateField(auto_now_add=True)
    is_published = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-published_date']


class Enquiry(models.Model):
    """Customer Consultation Enquiries Model (Blueprint Section 9 & 10)"""
    STATUS_CHOICES = [
        ('New', 'New'),
        ('Contacted', 'Contacted'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('Closed', 'Closed'),
    ]

    full_name = models.CharField(max_length=150)
    company_name = models.CharField(max_length=200, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=25)
    service = models.CharField(max_length=150, default='General Consultation')
    message = models.TextField(blank=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='New')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.full_name} ({self.company_name}) - {self.service}"

    class Meta:
        verbose_name_plural = 'Enquiries'
        ordering = ['-created_at']


class FAQ(models.Model):
    """Frequently Asked Questions (Blueprint Section 9)"""
    question = models.CharField(max_length=300)
    answer = models.TextField()
    category = models.CharField(max_length=100, default='General')
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.question

    class Meta:
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'
        ordering = ['order', 'id']


class WebsiteSetting(models.Model):
    """Website Settings Model (Blueprint Section 9 & 10)"""
    company_name = models.CharField(max_length=150, default='TenderSarthi')
    tagline = models.CharField(max_length=200, default='Your Complete Tender Solution Partner – From Registration to Final Award')
    logo = models.CharField(max_length=500, blank=True)
    phone = models.CharField(max_length=50, default='+91 62021 65869')
    email = models.EmailField(default='support@tendersarthi.in')
    whatsapp = models.CharField(max_length=50, default='+916202165869')
    address = models.TextField(default='Corporate Office: 402 Business Chambers, SG Highway, Ahmedabad, Gujarat - 380015')

    def __str__(self):
        return self.company_name
