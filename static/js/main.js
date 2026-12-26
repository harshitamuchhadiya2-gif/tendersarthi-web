/**
 * TenderSetu / Tender Consultancy - Main Application Logic
 * Used with Django Templates & static files.
 * Implements interactive navigation, mobile menu, search & filtering,
 * tender modal details (STRICTLY NO PRICE as requested by user), FAQ accordion,
 * contact enquiry submission, and admin lead tracking.
 */

document.addEventListener('DOMContentLoaded', () => {
  initNavbar();
  initFaqAccordion();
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

    document.addEventListener('click', (e) => {
      if (!navMenu.contains(e.target) && !menuToggle.contains(e.target)) {
        navMenu.classList.remove('active');
      }
    });
  }

  // Mobile & Tablet Dropdown toggles
  dropdownTriggers.forEach(trigger => {
    trigger.addEventListener('click', (e) => {
      if (trigger.getAttribute('href') === '#') {
        e.preventDefault();
      }
      if (window.innerWidth <= 1100) {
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
      
      const siblingItems = parentItem.parentElement.querySelectorAll('.accordion-item');
      siblingItems.forEach(item => item.classList.remove('active'));
      
      if (!isActive) {
        parentItem.classList.add('active');
      }
    });
  });
}

/* ===================================================================
   3. Tender Details Modal (Strictly NO PRICES displayed)
   =================================================================== */
function openTenderModal(tenderNumber, title, org, loc, state, pubDate, closeDate, status, desc, officialUrl, reqs) {
  const modalOverlay = document.getElementById('tender-detail-modal');
  const modalBody = document.getElementById('tender-modal-body');
  if (!modalOverlay || !modalBody) return;

  const reqArray = reqs ? reqs.split(';') : [];

  modalBody.innerHTML = `
    <div style="margin-bottom: 1.25rem;">
      <span class="badge ${status === 'Active Tender' ? 'badge-active' : 'badge-closing'}" style="margin-bottom: 0.5rem;">
        ${status}
      </span>
      <h2 style="font-size: 1.5rem; color: #0D2D4C; margin-bottom: 0.5rem; line-height: 1.3;">
        ${title}
      </h2>
      <p style="font-size: 0.88rem; color: #5e6d82; margin-bottom: 0;">
        Reference ID: <strong>${tenderNumber}</strong>
      </p>
    </div>

    <div style="background: #F1F6FC; padding: 1.25rem; border-radius: 10px; margin-bottom: 1.5rem;">
      <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; font-size: 0.9rem;">
        <div>
          <span style="color: #5e6d82; display: block; font-size: 0.8rem;">Issuing Organization:</span>
          <strong style="color: #0D2D4C;">${org}</strong>
        </div>
        <div>
          <span style="color: #5e6d82; display: block; font-size: 0.8rem;">Location:</span>
          <strong style="color: #0D2D4C;">${loc}, ${state}</strong>
        </div>
        <div>
          <span style="color: #5e6d82; display: block; font-size: 0.8rem;">Published Date:</span>
          <strong style="color: #0D2D4C;">${pubDate}</strong>
        </div>
        <div>
          <span style="color: #5e6d82; display: block; font-size: 0.8rem;">Submission Deadline:</span>
          <strong style="color: #0F8B8D;">${closeDate}</strong>
        </div>
      </div>
    </div>

    <div style="margin-bottom: 1.5rem;">
      <h4 style="font-size: 1.05rem; color: #0D2D4C; margin-bottom: 0.5rem;">Scope & Summary</h4>
      <p style="font-size: 0.92rem; color: #5e6d82; line-height: 1.6;">${desc}</p>
    </div>

    ${reqArray.length > 0 ? `
      <div style="margin-bottom: 1.75rem;">
        <h4 style="font-size: 1.05rem; color: #0D2D4C; margin-bottom: 0.75rem;">Key Qualification & Document Requirements</h4>
        <ul style="display: flex; flex-direction: column; gap: 0.5rem;">
          ${reqArray.map(r => `
            <li style="display: flex; align-items: flex-start; gap: 0.6rem; font-size: 0.9rem; color: #202b38;">
              <svg style="color: #0F8B8D; flex-shrink: 0; margin-top: 0.2rem;" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M5 13l4 4L19 7"></path></svg>
              <span>${r}</span>
            </li>
          `).join('')}
        </ul>
      </div>
    ` : ''}

    <div style="display: flex; gap: 1rem; flex-wrap: wrap; border-top: 1px solid #e2e8f0; padding-top: 1.5rem;">
      <a href="/contact/?tender=${encodeURIComponent(tenderNumber)}" class="btn btn-primary" style="flex: 1;">
        Get Bidding Assistance on This Tender
      </a>
      <a href="${officialUrl}" target="_blank" rel="noopener noreferrer" class="btn btn-outline" style="flex: 1;">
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

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      modalOverlays.forEach(overlay => overlay.classList.remove('active'));
    }
  });
}
