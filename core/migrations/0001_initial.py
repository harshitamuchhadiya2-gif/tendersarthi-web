from django.db import migrations, models

class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Service',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200)),
                ('slug', models.SlugField(blank=True, max_length=200, unique=True)),
                ('short_description', models.TextField()),
                ('description', models.TextField()),
                ('image', models.CharField(blank=True, help_text='Image URL or media path', max_length=500)),
                ('icon', models.CharField(default='document', help_text='Icon identifier', max_length=100)),
                ('is_active', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'ordering': ['id'],
            },
        ),
        migrations.CreateModel(
            name='Tender',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=300)),
                ('tender_number', models.CharField(max_length=100, unique=True, verbose_name='Reference ID / Tender Number')),
                ('department', models.CharField(max_length=200, verbose_name='Issuing Department')),
                ('organization', models.CharField(max_length=200, verbose_name='Issuing Organization')),
                ('state', models.CharField(max_length=100)),
                ('location', models.CharField(max_length=150, verbose_name='City / District')),
                ('category', models.CharField(choices=[('Goods', 'Goods & Supplies'), ('Works', 'Civil & Works'), ('Services', 'Services & Operations')], default='Goods', max_length=50)),
                ('published_date', models.DateField()),
                ('closing_date', models.DateField(verbose_name='Submission Deadline')),
                ('description', models.TextField(verbose_name='Scope & Summary')),
                ('official_url', models.URLField(max_length=500, verbose_name='Official Portal Source URL')),
                ('status', models.CharField(choices=[('Active Tender', 'Active Tender'), ('Closing Soon', 'Closing Soon'), ('Under Evaluation', 'Under Evaluation'), ('Closed', 'Closed')], default='Active Tender', max_length=50)),
                ('requirements', models.TextField(blank=True, help_text='Line-separated eligibility requirements')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'ordering': ['closing_date'],
            },
        ),
        migrations.CreateModel(
            name='Blog',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=250)),
                ('slug', models.SlugField(blank=True, max_length=250, unique=True)),
                ('category', models.CharField(default='Government Tenders', max_length=100)),
                ('image', models.CharField(blank=True, max_length=500)),
                ('short_description', models.TextField()),
                ('content', models.TextField()),
                ('author', models.CharField(default='TenderSetu Editorial Desk', max_length=100)),
                ('published_date', models.DateField(auto_now_add=True)),
                ('is_published', models.BooleanField(default=True)),
            ],
            options={
                'ordering': ['-published_date'],
            },
        ),
        migrations.CreateModel(
            name='Enquiry',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('full_name', models.CharField(max_length=150)),
                ('company_name', models.CharField(blank=True, max_length=200)),
                ('email', models.EmailField(max_length=254)),
                ('phone', models.CharField(max_length=25)),
                ('service', models.CharField(default='General Consultation', max_length=150)),
                ('message', models.TextField(blank=True)),
                ('status', models.CharField(choices=[('New', 'New'), ('Contacted', 'Contacted'), ('In Progress', 'In Progress'), ('Completed', 'Completed'), ('Closed', 'Closed')], default='New', max_length=30)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'verbose_name_plural': 'Enquiries',
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='FAQ',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('question', models.CharField(max_length=300)),
                ('answer', models.TextField()),
                ('category', models.CharField(default='General', max_length=100)),
                ('order', models.PositiveIntegerField(default=1)),
                ('is_active', models.BooleanField(default=True)),
            ],
            options={
                'verbose_name': 'FAQ',
                'verbose_name_plural': 'FAQs',
                'ordering': ['order', 'id'],
            },
        ),
        migrations.CreateModel(
            name='WebsiteSetting',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('company_name', models.CharField(default='TenderSetu', max_length=150)),
                ('tagline', models.CharField(default='Connecting Businesses to Opportunities', max_length=200)),
                ('logo', models.CharField(blank=True, max_length=500)),
                ('phone', models.CharField(default='+91 98765 43210', max_length=50)),
                ('email', models.EmailField(default='info@tendersetu.com', max_length=254)),
                ('whatsapp', models.CharField(default='+919876543210', max_length=50)),
                ('address', models.TextField(default='Corporate Tower, SG Highway, Ahmedabad, Gujarat - 380054')),
            ],
        ),
    ]
