/**
 * TenderSetu / Tender Consultancy - Main Application Logic
 * Implements interactive navigation, mobile menu, search & filtering,
 * tender modal details (NO PRICE as requested), FAQ accordion,
 * contact enquiry storage, and admin lead tracking.
 */

document.addEventListener('DOMContentLoaded', () => {
  initNavbar();
  initFaqAccordion();
  initTenderFilters();
  initContactForm();
  initModalHandlers();
});

/* ===================================================================
   1. Navbar & Mobile Menu
   =================================================================== */
function initNavbar() {
  const header = document.querySelector('.site-header');
  const menuToggle = document.querySelector('.menu-toggle');
  const navMenu = document.querySelector('.nav-menu');
  const dropdownTriggers = document.querySelectorAll('.nav-item-dropdown > .nav-link');

  // Sticky header shadow on scroll
  window.addEventListener('scroll', () => {
    if (window.scrollY > 20) {
      header?.classList.add('scrolled');
    } else {
      header?.classList.remove('scrolled');
    }
  });

  // Mobile menu toggle
  if (menuToggle && navMenu) {
    menuToggle.addEventListener('click', () => {
      navMenu.classList.toggle('active');
      const isExpanded = navMenu.classList.contains('active');
      menuToggle.setAttribute('aria-expanded', isExpanded);
    });

    // Close menu when clicking outside
    document.addEventListener('click', (e) => {
      if (!navMenu.contains(e.target) && !menuToggle.contains(e.target)) {
        navMenu.classList.remove('active');
      }
    });
  }

  // Mobile Dropdown toggles
  dropdownTriggers.forEach(trigger => {
    trigger.addEventListener('click', (e) => {
      if (window.innerWidth <= 768) {
        e.preventDefault();
        const parent = trigger.parentElement;
        parent.classList.toggle('open');
      }
    });
  });
}

/* ===================================================================
   2. FAQ Accordion
   =================================================================== */
function initFaqAccordion() {
  const accordionHeaders = document.querySelectorAll('.accordion-header');
  
  accordionHeaders.forEach(header => {
    header.addEventListener('click', () => {
      const parentItem = header.parentElement;
      const isActive = parentItem.classList.contains('active');
      
      // Close all other accordion items in the same container
      const siblingItems = parentItem.parentElement.querySelectorAll('.accordion-item');
      siblingItems.forEach(item => item.classList.remove('active'));
      
      // Toggle current item
      if (!isActive) {
        parentItem.classList.add('active');
      }
    });
  });
}

/* ===================================================================
   3. Tender Search, Filters & Detail Modal (NO PRICE PER USER REQUEST)
   =================================================================== */
const sampleTenders = [
  {
    id: "GEM/2026/B/89210",
    title: "Supply and Commissioning of Desktop Computers & Networking Gear",
    organization: "Department of Information Technology",
    state: "Gujarat",
    location: "Gandhinagar",
    category: "Goods",
    publishedDate: "15 Nov 2026",
    closingDate: "30 Nov 2026",
    status: "Active Tender",
    portal: "Government e-Marketplace (GeM)",
    description: "Procurement of high-performance desktop computing systems, switches, routers, and installation across district data centers in Gujarat.",
    requirements: [
      "OEM Authorization Certificate required",
      "Valid ISO 9001 and ISO 27001 certifications",
      "Past experience of executing similar IT supply projects within the last 3 financial years",
      "MSME / Startup exemption available for turnover & prior experience criteria"
    ],
    officialUrl: "https://gem.gov.in"
  },
  {
    id: "CPPP/2026/ED/1148",
    title: "Construction and Renovation of District Secondary School Building",
    organization: "State Education Infrastructure Mission",
    state: "Gujarat",
    location: "Ahmedabad",
    category: "Works",
    publishedDate: "12 Nov 2026",
    closingDate: "29 Nov 2026",
    status: "Active Tender",
    portal: "Central Public Procurement Portal (CPPP)",
    description: "Civil construction, electrification, plumbing, and structural enhancements for upgraded government higher secondary school blocks.",
    requirements: [
      "Class-A Contractor Registration with State PWD",
      "Solvency Certificate from Nationalized/Scheduled Bank",
      "EPF, ESIC, and GST registration certificates",
      "Completion certificate for at least one similar building construction work"
    ],
    officialUrl: "https://eprocure.gov.in"
  },
  {
    id: "MH/HEALTH/2026/902",
    title: "Comprehensive Bio-Medical Waste Management & Collection Services",
    organization: "Directorate of Medical Services",
    state: "Maharashtra",
    location: "Mumbai & Pune",
    category: "Services",
    publishedDate: "10 Nov 2026",
    closingDate: "05 Dec 2026",
    status: "Active Tender",
    portal: "Maharashtra e-Tender Portal",
    description: "Daily segregated collection, bar-coded GPS transport, treatment, and safe disposal of biomedical waste from regional healthcare facilities.",
    requirements: [
      "State Pollution Control Board valid authorization for Common Bio-medical Waste Treatment Facility (CBWTF)",
      "Dedicated GPS-enabled vehicles meeting regulatory norms",
      "Satisfactory performance certificate from state or municipal hospitals"
    ],
    officialUrl: "https://mahatenders.gov.in"
  },
  {
    id: "DL/TRANS/2026/044",
    title: "Design, Supply & Maintenance of Electric Bus Charging Infrastructure",
    organization: "Public Transport Corporation",
    state: "Delhi",
    location: "New Delhi",
    category: "Works",
    publishedDate: "08 Nov 2026",
    closingDate: "02 Dec 2026",
    status: "Active Tender",
    portal: "Delhi e-Procurement Portal",
    description: "Turnkey installation of CCS-2 standard DC fast chargers, power distribution transformers, and 3-year operations and maintenance.",
    requirements: [
      "Electrical Contractor License Grade-1",
      "OEM warranty and compliance with central electric authority standards",
      "Tender participation fee exemption for registered NSIC/MSME entities"
    ],
    officialUrl: "https://delhitenders.gov.in"
  },
  {
    id: "KA/SMART/2026/331",
    title: "Implementation of Smart Streetlighting & IoT Central Monitoring System",
    organization: "Municipal Development Corporation",
    state: "Karnataka",
    location: "Bengaluru",
    category: "Services",
    publishedDate: "05 Nov 2026",
    closingDate: "28 Nov 2026",
    status: "Closing Soon",
    portal: "e-Procurement Karnataka",
    description: "Installation of LED street luminaires equipped with LoRaWAN controllers and web-based dashboard monitoring for municipal zones.",
    requirements: [
      "BEE Star rating documentation for luminaires",
      "Demonstrated experience in smart city or urban municipal lighting projects",
      "Local service center establishment within 30 days of contract award"
    ],
    officialUrl: "https://kppp.karnataka.gov.in"
  },
  {
    id: "UP/IRR/2026/782",
    title: "Supply and Laying of High-Density Polyethylene (HDPE) Pipelines",
    organization: "Water Resources & Irrigation Department",
    state: "Uttar Pradesh",
    location: "Lucknow & Kanpur",
    category: "Works",
    publishedDate: "14 Nov 2026",
    closingDate: "08 Dec 2026",
    status: "Active Tender",
    portal: "UP e-Procurement System",
    description: "Supply of BIS certified HDPE pipe coils and jointing work for agricultural micro-irrigation pipeline networks.",
    requirements: [
      "BIS License (IS:4984) for HDPE pipe manufacturing",
      "Testing lab compliance certificates from accredited NABL labs",
      "Valid GSTIN and IT returns for consecutive 3 assessment years"
    ],
    officialUrl: "https://etender.up.nic.in"
  }
];

function initTenderFilters() {
  const tenderListContainer = document.getElementById('tender-cards-container');
  if (!tenderListContainer) return;

  const searchInput = document.getElementById('tender-search-input');
  const stateSelect = document.getElementById('tender-state-select');
  const deptSelect = document.getElementById('tender-dept-select');
  const categorySelect = document.getElementById('tender-category-select');

  function renderTenders() {
    const searchTerm = (searchInput?.value || '').toLowerCase().trim();
    const selectedState = stateSelect?.value || 'all';
    const selectedDept = deptSelect?.value || 'all';
    const selectedCategory = categorySelect?.value || 'all';

    const filtered = sampleTenders.filter(tender => {
      const matchesSearch = 
        tender.title.toLowerCase().includes(searchTerm) ||
        tender.organization.toLowerCase().includes(searchTerm) ||
        tender.id.toLowerCase().includes(searchTerm) ||
        tender.location.toLowerCase().includes(searchTerm);

      const matchesState = selectedState === 'all' || tender.state.toLowerCase() === selectedState.toLowerCase();
      const matchesDept = selectedDept === 'all' || tender.organization.toLowerCase().includes(selectedDept.toLowerCase());
      const matchesCategory = selectedCategory === 'all' || tender.category.toLowerCase() === selectedCategory.toLowerCase();

      return matchesSearch && matchesState && matchesDept && matchesCategory;
    });

    if (filtered.length === 0) {
      tenderListContainer.innerHTML = `
        <div style="text-align: center; padding: 3rem 1.5rem; background: #fff; border-radius: 12px; border: 1px solid #e2e8f0;">
          <p style="font-size: 1.1rem; color: #5e6d82; margin-bottom: 0.5rem; font-weight: 600;">No matching tenders found</p>
          <p style="font-size: 0.9rem; color: #8898aa;">Try clearing your filters or search keywords to view available opportunities.</p>
        </div>
      `;
      return;
    }

    tenderListContainer.innerHTML = filtered.map(tender => `
      <div class="tender-card">
        <div class="tender-card-details">
          <div class="tender-card-meta">
            <span class="badge ${tender.status === 'Active Tender' ? 'badge-active' : 'badge-closing'}">
              <span style="display:inline-block; width:6px; height:6px; border-radius:50%; background:currentColor;"></span>
              ${tender.status}
            </span>
            <span class="badge badge-department">${tender.category}</span>
            <span style="font-size: 0.8rem; color: #5e6d82; font-weight: 600;">Ref ID: ${tender.id}</span>
          </div>

          <h3 class="tender-title">${tender.title}</h3>

          <div class="tender-info-row">
            <span class="tender-info-item">
              <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"></path></svg>
              ${tender.organization}
            </span>
            <span class="tender-info-item">
              <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"></path><path d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"></path></svg>
              ${tender.location}, ${tender.state}
            </span>
            <span class="tender-info-item">
              <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></svg>
              Closing Date: <strong>${tender.closingDate}</strong>
            </span>
          </div>
        </div>

        <div class="tender-card-actions">
          <button class="btn btn-primary btn-sm view-tender-btn" data-id="${tender.id}">
            View Details
            <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"></path></svg>
          </button>
          <a href="contact.html?tender=${encodeURIComponent(tender.id)}" class="btn btn-outline btn-sm">
            Consult on This
          </a>
        </div>
      </div>
    `).join('');

    // Attach click listeners to "View Details"
    document.querySelectorAll('.view-tender-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const tenderId = btn.getAttribute('data-id');
        openTenderModal(tenderId);
      });
    });
  }

  // Initial render
  renderTenders();

  // Event Listeners for search & filters
  searchInput?.addEventListener('input', renderTenders);
  stateSelect?.addEventListener('change', renderTenders);
  deptSelect?.addEventListener('change', renderTenders);
  categorySelect?.addEventListener('change', renderTenders);
}

/* ===================================================================
   4. Tender Details Modal (Strictly NO PRICES displayed)
   =================================================================== */
function openTenderModal(tenderId) {
  const tender = sampleTenders.find(t => t.id === tenderId);
  if (!tender) return;

  const modalOverlay = document.getElementById('tender-detail-modal');
  const modalBody = document.getElementById('tender-modal-body');
  if (!modalOverlay || !modalBody) return;

  modalBody.innerHTML = `
    <div style="margin-bottom: 1.25rem;">
      <span class="badge ${tender.status === 'Active Tender' ? 'badge-active' : 'badge-closing'}" style="margin-bottom: 0.5rem;">
        ${tender.status}
      </span>
      <h2 style="font-size: 1.5rem; color: #0D2D4C; margin-bottom: 0.5rem; line-height: 1.3;">
        ${tender.title}
      </h2>
      <p style="font-size: 0.88rem; color: #5e6d82; margin-bottom: 0;">
        Reference ID: <strong>${tender.id}</strong> | Portal: <strong>${tender.portal}</strong>
      </p>
    </div>

    <div style="background: #F1F6FC; padding: 1.25rem; border-radius: 10px; margin-bottom: 1.5rem;">
      <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; font-size: 0.9rem;">
        <div>
          <span style="color: #5e6d82; display: block; font-size: 0.8rem;">Issuing Department:</span>
          <strong style="color: #0D2D4C;">${tender.organization}</strong>
        </div>
        <div>
          <span style="color: #5e6d82; display: block; font-size: 0.8rem;">Location:</span>
          <strong style="color: #0D2D4C;">${tender.location}, ${tender.state}</strong>
        </div>
        <div>
          <span style="color: #5e6d82; display: block; font-size: 0.8rem;">Published Date:</span>
          <strong style="color: #0D2D4C;">${tender.publishedDate}</strong>
        </div>
        <div>
          <span style="color: #5e6d82; display: block; font-size: 0.8rem;">Submission Deadline:</span>
          <strong style="color: #0F8B8D;">${tender.closingDate}</strong>
        </div>
      </div>
    </div>

    <div style="margin-bottom: 1.5rem;">
      <h4 style="font-size: 1.05rem; color: #0D2D4C; margin-bottom: 0.5rem;">Scope & Summary</h4>
      <p style="font-size: 0.92rem; color: #5e6d82; line-height: 1.6;">${tender.description}</p>
    </div>

    <div style="margin-bottom: 1.75rem;">
      <h4 style="font-size: 1.05rem; color: #0D2D4C; margin-bottom: 0.75rem;">Key Qualification & Document Requirements</h4>
      <ul style="display: flex; flex-direction: column; gap: 0.5rem;">
        ${tender.requirements.map(req => `
          <li style="display: flex; align-items: flex-start; gap: 0.6rem; font-size: 0.9rem; color: #202b38;">
            <svg style="color: #0F8B8D; flex-shrink: 0; margin-top: 0.2rem;" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M5 13l4 4L19 7"></path></svg>
            <span>${req}</span>
          </li>
        `).join('')}
      </ul>
    </div>

    <div style="display: flex; gap: 1rem; flex-wrap: wrap; border-top: 1px solid #e2e8f0; padding-top: 1.5rem;">
      <a href="contact.html?tender=${encodeURIComponent(tender.id)}" class="btn btn-primary" style="flex: 1;">
        Get Bidding Assistance on This Tender
      </a>
      <a href="${tender.officialUrl}" target="_blank" rel="noopener noreferrer" class="btn btn-outline" style="flex: 1;">
        Visit Official Portal Source
        <svg width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M18 13v6a2 2 0 01-2 2H5a2 2 0 01-2-2V8a2 2 0 012-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
      </a>
    </div>
  `;

  modalOverlay.classList.add('active');
}

function initModalHandlers() {
  const modalOverlays = document.querySelectorAll('.modal-overlay');
  modalOverlays.forEach(overlay => {
    const closeBtn = overlay.querySelector('.modal-close-btn');
    closeBtn?.addEventListener('click', () => overlay.classList.remove('active'));

    overlay.addEventListener('click', (e) => {
      if (e.target === overlay) {
        overlay.classList.remove('active');
      }
    });
  });

  // ESC key to close modal
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      modalOverlays.forEach(overlay => overlay.classList.remove('active'));
    }
  });
}

/* ===================================================================
   5. Contact & Consultation Enquiry Form
   =================================================================== */
function initContactForm() {
  const enquiryForm = document.getElementById('consultation-enquiry-form');
  if (!enquiryForm) return;

  // Pre-fill tender reference if passed in query string (?tender=ID)
  const urlParams = new URLSearchParams(window.location.search);
  const tenderParam = urlParams.get('tender');
  const serviceParam = urlParams.get('service');
  
  const messageInput = document.getElementById('form-message');
  const serviceSelect = document.getElementById('form-service');

  if (tenderParam && messageInput) {
    messageInput.value = `Hello TenderSetu team, I am interested in consultancy and bid preparation assistance for Tender Reference ID: ${tenderParam}. Please guide me on documents, eligibility, and the next steps.`;
  }
  if (serviceParam && serviceSelect) {
    serviceSelect.value = serviceParam;
  }

  enquiryForm.addEventListener('submit', (e) => {
    e.preventDefault();

    const fullName = document.getElementById('form-fullname')?.value.trim();
    const company = document.getElementById('form-company')?.value.trim();
    const email = document.getElementById('form-email')?.value.trim();
    const phone = document.getElementById('form-phone')?.value.trim();
    const service = document.getElementById('form-service')?.value;
    const message = document.getElementById('form-message')?.value.trim();

    if (!fullName || !email || !phone) {
      showToast("Please fill in all required fields (Name, Email, Phone).");
      return;
    }

    const newEnquiry = {
      id: 'ENQ-' + Date.now(),
      fullName,
      company: company || 'Not specified',
      email,
      phone,
      service: service || 'General Consultation',
      message: message || 'N/A',
      status: 'New',
      createdAt: new Date().toLocaleString()
    };

    // Save to localStorage for demo persistence (Django/MongoDB simulation)
    const existing = JSON.parse(localStorage.getItem('tendersetu_enquiries') || '[]');
    existing.unshift(newEnquiry);
    localStorage.setItem('tendersetu_enquiries', JSON.stringify(existing));

    // Reset Form
    enquiryForm.reset();

    // Show Confirmation Feedback
    showToast("Enquiry submitted successfully! Our consultant will call you shortly.");

    // If an enquiry confirmation banner/modal exists:
    const confirmationModal = document.getElementById('enquiry-success-modal');
    if (confirmationModal) {
      confirmationModal.classList.add('active');
    }
  });
}

/* Toast helper */
function showToast(message) {
  let toast = document.querySelector('.toast-notice');
  if (!toast) {
    toast = document.createElement('div');
    toast.className = 'toast-notice';
    document.body.appendChild(toast);
  }

  toast.innerHTML = `
    <svg width="20" height="20" fill="none" stroke="#10b981" stroke-width="2" viewBox="0 0 24 24"><path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
    <span>${message}</span>
  `;

  toast.classList.add('show');
  setTimeout(() => {
    toast.classList.remove('show');
  }, 4500);
}
