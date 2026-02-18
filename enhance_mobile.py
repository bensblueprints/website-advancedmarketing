#!/usr/bin/env python3
"""
Enhanced mobile menu with full-screen polished slide animation
"""

import os
import re

ENHANCED_MOBILE_CSS = """
        /* =============================================
           ENHANCED MOBILE MENU - Full Screen Slide
           ============================================= */

        /* Mobile Menu Toggle - Enhanced */
        .mobile-menu-toggle {
            display: none;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            width: 48px;
            height: 48px;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.1);
            border-radius: 8px;
            cursor: pointer;
            padding: 0;
            z-index: 1002;
            position: relative;
            transition: all 0.3s ease;
        }

        .mobile-menu-toggle:hover {
            background: rgba(255,255,255,0.1);
        }

        .mobile-menu-toggle span {
            display: block;
            width: 20px;
            height: 2px;
            background: #fff;
            transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
            position: relative;
        }

        .mobile-menu-toggle span::before,
        .mobile-menu-toggle span::after {
            content: '';
            position: absolute;
            left: 0;
            width: 20px;
            height: 2px;
            background: #fff;
            transition: all 0.4s cubic-bezier(0.68, -0.55, 0.265, 1.55);
        }

        .mobile-menu-toggle span::before { top: -6px; }
        .mobile-menu-toggle span::after { bottom: -6px; }

        .mobile-menu-toggle.active {
            background: transparent;
            border-color: transparent;
        }

        .mobile-menu-toggle.active span {
            background: transparent;
        }

        .mobile-menu-toggle.active span::before {
            top: 0;
            transform: rotate(45deg);
            background: #fff;
        }

        .mobile-menu-toggle.active span::after {
            bottom: 0;
            transform: rotate(-45deg);
            background: #fff;
        }

        /* Mobile Menu Overlay - Full Screen */
        .mobile-menu-overlay {
            display: none;
            position: fixed;
            inset: 0;
            background: rgba(0, 0, 0, 0.7);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            opacity: 0;
            visibility: hidden;
            transition: all 0.4s ease;
            z-index: 998;
        }

        .mobile-menu-overlay.active {
            opacity: 1;
            visibility: visible;
        }

        /* Mobile Slide Menu - Full Width Right Panel */
        .mobile-slide-menu {
            display: none;
            position: fixed;
            top: 0;
            right: 0;
            width: 100%;
            max-width: 100%;
            height: 100vh;
            height: 100dvh;
            background: linear-gradient(180deg, #0d0d0d 0%, #111111 50%, #0a0a0a 100%);
            padding: 0;
            transform: translateX(100%);
            transition: transform 0.5s cubic-bezier(0.4, 0, 0.2, 1);
            z-index: 999;
            overflow-y: auto;
            overflow-x: hidden;
        }

        .mobile-slide-menu.active {
            transform: translateX(0);
        }

        /* Mobile Menu Header */
        .mobile-menu-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 1.5rem;
            border-bottom: 1px solid rgba(255,255,255,0.06);
            position: sticky;
            top: 0;
            background: rgba(13, 13, 13, 0.95);
            backdrop-filter: blur(10px);
            z-index: 10;
        }

        .mobile-menu-logo {
            height: 28px;
            opacity: 0.9;
        }

        .mobile-menu-close {
            width: 40px;
            height: 40px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.1);
            border-radius: 50%;
            cursor: pointer;
            transition: all 0.3s ease;
        }

        .mobile-menu-close:hover {
            background: rgba(255,255,255,0.1);
            transform: rotate(90deg);
        }

        .mobile-menu-close svg {
            width: 16px;
            height: 16px;
            stroke: #fff;
            stroke-width: 2;
        }

        /* Mobile Menu Content */
        .mobile-menu-content {
            padding: 1.5rem;
        }

        /* Main Navigation Links */
        .mobile-nav-links {
            display: flex;
            flex-direction: column;
            gap: 0;
            margin-bottom: 1.5rem;
        }

        .mobile-nav-links a {
            display: flex;
            align-items: center;
            padding: 1.1rem 0;
            color: rgba(255,255,255,0.9);
            text-decoration: none;
            font-size: 1.15rem;
            font-weight: 500;
            letter-spacing: -0.01em;
            border-bottom: 1px solid rgba(255,255,255,0.05);
            transition: all 0.3s ease;
        }

        .mobile-nav-links a:hover,
        .mobile-nav-links a:active {
            color: var(--accent, #c9a962);
        }

        .mobile-nav-links a:last-child {
            border-bottom: none;
        }

        /* CTA Button in Menu */
        .mobile-menu-cta {
            margin-bottom: 2rem;
        }

        .mobile-menu-cta a {
            display: flex;
            align-items: center;
            justify-content: center;
            width: 100%;
            padding: 1rem 1.5rem;
            background: linear-gradient(135deg, var(--accent, #c9a962) 0%, var(--accent-dark, #a88a45) 100%);
            color: #000 !important;
            text-decoration: none;
            font-weight: 600;
            font-size: 0.95rem;
            letter-spacing: 0.03em;
            text-transform: uppercase;
            border-radius: 8px;
            transition: all 0.3s ease;
            box-shadow: 0 4px 20px rgba(201, 169, 98, 0.25);
        }

        .mobile-menu-cta a:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 30px rgba(201, 169, 98, 0.35);
        }

        /* Industries Section */
        .mobile-industries-section {
            padding-top: 1.5rem;
            border-top: 1px solid rgba(255,255,255,0.06);
        }

        .mobile-industries-title {
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 0.2em;
            color: rgba(255,255,255,0.35);
            margin-bottom: 1rem;
            padding-left: 0.25rem;
        }

        .mobile-industries-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 0.6rem;
        }

        .mobile-industries-grid a {
            display: flex;
            align-items: center;
            gap: 0.6rem;
            padding: 0.85rem 0.9rem;
            color: rgba(255,255,255,0.7);
            text-decoration: none;
            font-size: 0.85rem;
            font-weight: 450;
            border-radius: 8px;
            transition: all 0.25s ease;
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.04);
        }

        .mobile-industries-grid a:hover,
        .mobile-industries-grid a.active {
            background: rgba(255,255,255,0.08);
            border-color: rgba(255,255,255,0.1);
            color: #fff;
            transform: translateY(-1px);
        }

        .mobile-industries-grid a .industry-icon {
            font-size: 1.1rem;
            line-height: 1;
        }

        /* Body Lock */
        body.menu-open {
            overflow: hidden;
            position: fixed;
            width: 100%;
            height: 100%;
        }

        /* ===== MOBILE BREAKPOINT ===== */
        @media (max-width: 768px) {
            .mobile-menu-toggle,
            .mobile-menu-overlay,
            .mobile-slide-menu {
                display: flex;
            }

            .mobile-slide-menu {
                display: block;
            }

            .nav-dropdown,
            .nav-links,
            .nav-cta,
            .header-cta {
                display: none !important;
            }

            nav, header {
                padding: 0.75rem 0;
            }

            nav .container,
            header .container,
            .header-content {
                display: flex;
                justify-content: space-between;
                align-items: center;
            }

            .logo img,
            .header-content .logo {
                height: 32px !important;
                max-height: 32px !important;
            }

            .container {
                padding: 0 1.25rem;
            }

            /* Hero Section */
            .hero {
                min-height: auto;
                padding: 4.5rem 0 3rem;
            }

            .hero-grid {
                display: flex;
                flex-direction: column;
                gap: 2rem;
                text-align: center;
            }

            .hero-content {
                order: 1;
            }

            .hero-visual {
                order: 2;
                width: 100%;
            }

            .hero-label,
            .hero-badge {
                font-size: 0.65rem;
                letter-spacing: 0.2em;
                margin-bottom: 0.75rem;
                display: inline-block;
            }

            .hero h1 {
                font-size: 2rem !important;
                line-height: 1.12 !important;
                margin-bottom: 1rem;
                letter-spacing: -0.02em;
            }

            .hero-text,
            .hero-subtitle,
            .hero p {
                font-size: 1rem;
                line-height: 1.65;
                margin-bottom: 1.5rem;
                opacity: 0.85;
            }

            /* Hero Stats */
            .hero-stats {
                display: flex;
                justify-content: center;
                gap: 2rem;
                padding: 1.25rem 0;
                margin-bottom: 1.5rem;
            }

            .stat-item,
            .stat {
                text-align: center;
            }

            .stat-number {
                font-size: 2.25rem !important;
                line-height: 1.1;
                font-weight: 700;
            }

            .stat-label {
                font-size: 0.65rem;
                text-transform: uppercase;
                letter-spacing: 0.1em;
                opacity: 0.65;
                margin-top: 0.25rem;
            }

            /* Hero CTAs */
            .hero-ctas {
                display: flex;
                flex-direction: column;
                gap: 0.75rem;
                width: 100%;
            }

            .hero-ctas .btn,
            .hero-ctas a,
            .cta-primary,
            .cta-secondary {
                width: 100%;
                justify-content: center;
                padding: 1rem 1.5rem;
                font-size: 0.85rem;
                text-align: center;
            }

            /* Browser Mockup */
            .browser-frame,
            .browser-mockup {
                border-radius: 10px;
                overflow: hidden;
                box-shadow: 0 30px 70px rgba(0,0,0,0.5);
            }

            .floating-badge,
            .floating-testimonial,
            .floating-card {
                display: none;
            }

            /* Sections */
            section {
                padding: 3.5rem 0;
            }

            .section-header {
                margin-bottom: 2rem;
                text-align: center;
            }

            .section-label {
                font-size: 0.6rem;
                letter-spacing: 0.25em;
                margin-bottom: 0.75rem;
            }

            .section-title {
                font-size: 1.6rem !important;
                line-height: 1.2;
                margin-bottom: 0.75rem;
            }

            .section-subtitle {
                font-size: 0.95rem;
                line-height: 1.6;
                opacity: 0.8;
            }

            /* Cards */
            .pain-grid,
            .problems-grid,
            .features-grid {
                display: flex;
                flex-direction: column;
                gap: 1rem;
            }

            .pain-card,
            .problem-card,
            .feature-card {
                padding: 1.5rem;
                border-radius: 12px;
            }

            .pain-card h3,
            .problem-card h3 {
                font-size: 1.1rem;
                margin-bottom: 0.5rem;
            }

            .pain-card p,
            .problem-card p {
                font-size: 0.9rem;
                line-height: 1.6;
            }

            /* Solution */
            .solution-grid {
                display: flex;
                flex-direction: column;
                gap: 2.5rem;
            }

            .solution-content h2 {
                font-size: 1.6rem;
                text-align: center;
            }

            .solution-text {
                font-size: 0.95rem;
                text-align: center;
            }

            /* Pricing */
            .pricing-card {
                padding: 2rem 1.5rem;
                border-radius: 14px;
            }

            .pricing-title {
                font-size: 1.3rem;
            }

            .pricing-number {
                font-size: 3.25rem;
            }

            .pricing-features li {
                font-size: 0.9rem;
                padding: 0.8rem 0;
            }

            .pricing-cta {
                padding: 1rem;
                font-size: 0.9rem;
                border-radius: 8px;
            }

            /* Contact Form */
            .contact-section {
                padding: 3rem 0;
            }

            .contact-form-container {
                padding: 1.75rem;
                border-radius: 14px;
            }

            .form-group input,
            .form-group select,
            .form-group textarea {
                padding: 1rem;
                font-size: 16px;
                border-radius: 8px;
            }

            .form-submit {
                padding: 1rem;
                font-size: 0.95rem;
                border-radius: 8px;
            }

            /* Examples Grid */
            .examples-grid {
                display: grid;
                grid-template-columns: repeat(2, 1fr);
                gap: 0.75rem;
            }

            .example-card {
                border-radius: 10px;
                overflow: hidden;
            }

            .example-info {
                padding: 0.85rem;
            }

            .example-info h3 {
                font-size: 0.8rem;
                margin-bottom: 0.25rem;
            }

            .example-info p {
                font-size: 0.7rem;
            }

            .buy-btn {
                margin: 0 0.6rem 0.6rem;
                padding: 0.6rem;
                font-size: 0.75rem;
                border-radius: 6px;
            }

            /* Footer */
            footer {
                padding: 2.5rem 0;
                text-align: center;
            }

            footer p {
                font-size: 0.8rem;
            }
        }

        @media (max-width: 380px) {
            .hero h1 {
                font-size: 1.75rem !important;
            }

            .section-title {
                font-size: 1.4rem !important;
            }

            .mobile-industries-grid {
                grid-template-columns: 1fr;
            }

            .examples-grid {
                grid-template-columns: 1fr;
            }
        }
"""

ENHANCED_MOBILE_JS = """
    <script>
    (function() {
        // Wait for DOM
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', initMobileMenu);
        } else {
            initMobileMenu();
        }

        function initMobileMenu() {
            // Skip if already initialized
            if (document.querySelector('.mobile-slide-menu')) return;

            const nav = document.querySelector('nav') || document.querySelector('header');
            if (!nav) return;

            const container = nav.querySelector('.container') || nav;

            // Create toggle button
            const toggle = document.createElement('button');
            toggle.className = 'mobile-menu-toggle';
            toggle.setAttribute('aria-label', 'Open menu');
            toggle.innerHTML = '<span></span>';

            // Create overlay
            const overlay = document.createElement('div');
            overlay.className = 'mobile-menu-overlay';

            // Create slide menu
            const slideMenu = document.createElement('div');
            slideMenu.className = 'mobile-slide-menu';

            // Get logo
            const logoImg = nav.querySelector('.logo img');
            const logoSrc = logoImg ? logoImg.src : '';

            // Get CTA
            const ctaLink = nav.querySelector('.nav-cta, .header-cta, [href="#contact"]');
            const ctaText = ctaLink ? ctaLink.textContent.trim() : 'Get Started';
            const ctaHref = ctaLink ? ctaLink.getAttribute('href') : '#contact';

            // Industries
            const industries = [
                { path: 'roofer', name: 'Roofer', icon: '🏠' },
                { path: 'lawyer', name: 'Lawyer', icon: '⚖️' },
                { path: 'doctor', name: 'Doctor', icon: '🩺' },
                { path: 'aesthetician', name: 'Aesthetician', icon: '✨' },
                { path: 'accountant', name: 'Accountant', icon: '📊' },
                { path: 'dentist', name: 'Dentist', icon: '🦷' },
                { path: 'real-estate', name: 'Real Estate', icon: '🏡' },
                { path: 'plumber', name: 'Plumber', icon: '🔧' },
                { path: 'hvac', name: 'HVAC', icon: '❄️' },
                { path: 'personal-trainer', name: 'Trainer', icon: '💪' },
                { path: 'restaurant', name: 'Restaurant', icon: '🍽️' },
                { path: 'wedding-photographer', name: 'Photo', icon: '📸' },
                { path: 'auto-repair', name: 'Auto', icon: '🚗' },
                { path: 'chiropractor', name: 'Chiro', icon: '🦴' },
                { path: 'financial-advisor', name: 'Finance', icon: '💰' }
            ];

            const currentPath = window.location.pathname.replace(/\\//g, '');

            const industriesHTML = industries.map(ind => {
                const isActive = currentPath === ind.path ? ' active' : '';
                return `<a href="/${ind.path}/"${isActive ? ' class="active"' : ''}><span class="industry-icon">${ind.icon}</span>${ind.name}</a>`;
            }).join('');

            slideMenu.innerHTML = `
                <div class="mobile-menu-header">
                    ${logoSrc ? `<img src="${logoSrc}" alt="Logo" class="mobile-menu-logo">` : '<span></span>'}
                    <button class="mobile-menu-close" aria-label="Close menu">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
                            <line x1="18" y1="6" x2="6" y2="18"></line>
                            <line x1="6" y1="6" x2="18" y2="18"></line>
                        </svg>
                    </button>
                </div>
                <div class="mobile-menu-content">
                    <nav class="mobile-nav-links">
                        <a href="/">Home</a>
                        <a href="#solution">Features</a>
                        <a href="#pricing">Pricing</a>
                        <a href="#contact">Contact</a>
                    </nav>
                    <div class="mobile-menu-cta">
                        <a href="${ctaHref}">${ctaText}</a>
                    </div>
                    <div class="mobile-industries-section">
                        <div class="mobile-industries-title">Service Industries</div>
                        <div class="mobile-industries-grid">
                            ${industriesHTML}
                        </div>
                    </div>
                </div>
            `;

            // Append elements
            container.appendChild(toggle);
            document.body.appendChild(overlay);
            document.body.appendChild(slideMenu);

            // Get close button
            const closeBtn = slideMenu.querySelector('.mobile-menu-close');

            // Scroll position
            let scrollPos = 0;

            function openMenu() {
                scrollPos = window.scrollY;
                toggle.classList.add('active');
                toggle.setAttribute('aria-label', 'Close menu');
                overlay.classList.add('active');
                slideMenu.classList.add('active');
                document.body.classList.add('menu-open');
                document.body.style.top = `-${scrollPos}px`;
            }

            function closeMenu() {
                toggle.classList.remove('active');
                toggle.setAttribute('aria-label', 'Open menu');
                overlay.classList.remove('active');
                slideMenu.classList.remove('active');
                document.body.classList.remove('menu-open');
                document.body.style.top = '';
                window.scrollTo(0, scrollPos);
            }

            toggle.addEventListener('click', function() {
                if (slideMenu.classList.contains('active')) {
                    closeMenu();
                } else {
                    openMenu();
                }
            });

            closeBtn.addEventListener('click', closeMenu);
            overlay.addEventListener('click', closeMenu);

            // Close on link click
            slideMenu.querySelectorAll('a').forEach(link => {
                link.addEventListener('click', function(e) {
                    closeMenu();
                    // Smooth scroll for anchor links
                    const href = this.getAttribute('href');
                    if (href.startsWith('#')) {
                        e.preventDefault();
                        setTimeout(() => {
                            const target = document.querySelector(href);
                            if (target) {
                                target.scrollIntoView({ behavior: 'smooth' });
                            }
                        }, 300);
                    }
                });
            });

            // Close on escape
            document.addEventListener('keydown', function(e) {
                if (e.key === 'Escape' && slideMenu.classList.contains('active')) {
                    closeMenu();
                }
            });
        }
    })();
    </script>
"""


def enhance_mobile(filepath):
    """Add enhanced mobile CSS and JS"""
    if not os.path.exists(filepath):
        print(f"Not found: {filepath}")
        return False

    with open(filepath, 'r') as f:
        content = f.read()

    # Remove old premium mobile CSS
    content = re.sub(r'/\* =+\s*PREMIUM MOBILE EXPERIENCE.*?(?=\n\s*</style>)', '', content, flags=re.DOTALL)
    content = re.sub(r'/\* =+\s*ENHANCED MOBILE MENU.*?(?=\n\s*</style>)', '', content, flags=re.DOTALL)

    # Remove old mobile JS
    content = re.sub(r'<script>\s*\(function\(\)\s*\{\s*// Create mobile menu.*?</script>', '', content, flags=re.DOTALL)
    content = re.sub(r'<script>\s*\(function\(\)\s*\{\s*// Wait for DOM.*?</script>', '', content, flags=re.DOTALL)

    # Add enhanced mobile CSS before </style>
    if '</style>' in content:
        content = content.replace('</style>', ENHANCED_MOBILE_CSS + '\n    </style>', 1)

    # Add enhanced mobile JS before </body>
    if '</body>' in content:
        content = content.replace('</body>', ENHANCED_MOBILE_JS + '\n</body>')

    with open(filepath, 'w') as f:
        f.write(content)

    print(f"Enhanced: {filepath}")
    return True


def main():
    print("Enhancing mobile experience...\n")

    base_dir = "/Users/blackhat01/web-design-landing"

    # Main page
    enhance_mobile(f"{base_dir}/index.html")

    # All industry pages
    industries = [
        "roofer", "lawyer", "doctor", "aesthetician", "accountant",
        "dentist", "real-estate", "plumber", "hvac", "personal-trainer",
        "restaurant", "wedding-photographer", "auto-repair", "chiropractor",
        "financial-advisor"
    ]

    for industry in industries:
        enhance_mobile(f"{base_dir}/{industry}/index.html")

    print("\nMobile experience enhanced!")


if __name__ == "__main__":
    main()
