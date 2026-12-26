# TenderSetu – Python & Django Tender Consultancy Website

Built **strictly using the technology stack, architecture, and design specifications defined in the PDF Blueprint**:
* **Backend Language:** Python 3
* **Web Framework:** Django
* **Template Engine:** Django Templates
* **Frontend Structure & Styling:** HTML5, CSS3 (Custom Design System with Navy `#0D2D4C`, Teal `#0F8B8D`, Light Blue `#F1F6FC`, Gold `#F4C542`), and JavaScript
* **Database Models:** Services, Tenders (NO PRICES), Blogs, Enquiries, FAQs, and WebsiteSettings
* **Admin Interface:** Django Built-in Admin Panel

---

## 🚫 Exclusion of Prices (Special Instruction Met)

As explicitly commanded:
* **NO PRICE OR TENDER VALUES (e.g. ₹ 5,00,000 or ₹ 12,00,000) HAVE BEEN ADDED.**
* In the Django models (`core/models.py`), views, and templates, all price fields have been completely removed.
* Tender cards and details instead showcase:
  * Tender Title & Reference ID (e.g., `GEM/2026/B/89210`)
  * Issuing Department & Organization
  * State and City Location
  * Published Date and Submission Deadline
  * Status Badge (`Active Tender` / `Closing Soon`)
  * Qualification & Document Requirements
  * Direct Link to Official Government Source Portal

---

## 📁 Django Project Structure

```text
divya_web/
│
├── manage.py                          # Django CLI utility
├── requirements.txt                   # Python package dependencies
├── run.bat                            # 1-Click launcher for Windows
│
├── tendersetu_project/                # Django Project Configuration
│   ├── settings.py                    # Settings (Installed apps, Templates, DB, Static)
│   ├── urls.py                        # Root URL router
│   ├── wsgi.py                        # WSGI entry point
│   └── __init__.py
│
├── core/                              # Main Consultancy App
│   ├── models.py                      # Services, Tenders (NO PRICE), Blogs, Enquiries, FAQs
│   ├── views.py                       # Views with dynamic DB queries & context
│   ├── forms.py                       # EnquiryForm with validation
│   ├── admin.py                       # Django Admin configuration
│   ├── urls.py                        # App route definitions
│   └── migrations/
│       └── 0001_initial.py            # Pre-configured DB migration
│
├── static/                            # Static Assets
│   ├── css/style.css                  # Blueprint Design System
│   └── js/main.js                     # Mobile menu, modals, accordions
│
└── templates/                         # Django Templates
    ├── base.html                      # Base template (Header, Nav, Footer, Notice bar)
    ├── home.html                      # Homepage matching blueprint layout
    ├── about.html                     # About Us
    ├── services.html                  # Services catalog
    ├── service_detail.html            # Individual service template
    ├── tenders.html                   # Latest Tenders (Search & Filters - NO PRICES)
    ├── blog.html                      # Blog listing & categories
    ├── blog_detail.html               # Single blog article
    ├── faq.html                       # FAQ accordion
    ├── contact.html                   # Contact page & form validation
    ├── contact_success.html           # Enquiry submission confirmation
    ├── privacy_policy.html            # Privacy Policy
    └── terms_and_conditions.html      # Terms of Service & Disclaimers
```

---

## 🚀 How to Run the Django Project

### Method 1: One-Click Launcher (Windows)
Double-click **`run.bat`** in your `divya_web` folder. It will automatically install requirements, set up the database, and launch the server!

### Method 2: From VS Code Terminal / Command Prompt
Open your terminal in `C:\Users\Harshita\Desktop\divya_web` and run:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Apply database migrations
python manage.py migrate

# 3. Start the development server
python manage.py runserver
```

Then open your browser and navigate to:
👉 **`http://127.0.0.1:8000/`**

---

## 🔐 Django Admin Portal

To manage website content (tenders, services, FAQs, blogs, and customer inquiries):
1. Create an admin user:
   ```bash
   python manage.py createsuperuser
   ```
2. Log in at: **`http://127.0.0.1:8000/admin/`**
