#!/usr/bin/env python3
"""
Premium mobile experience for all landing pages
Includes: hamburger menu, refined layouts, smooth animations
"""

import os
import re

PREMIUM_MOBILE_CSS = """
        /* =============================================
           PREMIUM MOBILE EXPERIENCE
           Refined for iPhone 14 Pro Max (430px)
           ============================================= */

        /* Mobile Menu Toggle */
        .mobile-menu-toggle {
            display: none;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            width: 44px;
            height: 44px;
            background: transparent;
            border: none;
            cursor: pointer;
            padding: 0;
            z-index: 1002;
            position: relative;
        }

        .mobile-menu-toggle span {
            display: block;
            width: 22px;
            height: 2px;
            background: currentColor;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
        }

        .mobile-menu-toggle span::before,
        .mobile-menu-toggle span::after {
            content: '';
            position: absolute;
            left: 0;
            width: 22px;
            height: 2px;
            background: currentColor;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }

        .mobile-menu-toggle span::before { top: -7px; }
        .mobile-menu-toggle span::after { bottom: -7px; }

        .mobile-menu-toggle.active span {
            background: transparent;
        }

        .mobile-menu-toggle.active span::before {
            top: 0;
            transform: rotate(45deg);
        }

        .mobile-menu-toggle.active span::after {
            bottom: 0;
            transform: rotate(-45deg);
        }

        /* Mobile Menu Overlay */
        .mobile-menu-overlay {
            display: none;
            position: fixed;
            inset: 0;
            background: rgba(0, 0, 0, 0.6);
            backdrop-filter: blur(4px);
            opacity: 0;
            visibility: hidden;
            transition: all 0.3s ease;
            z-index: 999;
        }

        .mobile-menu-overlay.active {
            opacity: 1;
            visibility: visible;
        }

        /* Mobile Slide Menu */
        .mobile-slide-menu {
            display: none;
            position: fixed;
            top: 0;
            right: -100%;
            width: 85%;
            max-width: 320px;
            height: 100vh;
            height: 100dvh;
            background: linear-gradient(180deg, rgba(20, 20, 20, 0.99) 0%, rgba(10, 10, 10, 0.99) 100%);
            backdrop-filter: blur(20px);
            padding: 5rem 1.5rem 2rem;
            transition: right 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            z-index: 1000;
            overflow-y: auto;
            border-left: 1px solid rgba(255,255,255,0.08);
        }

        .mobile-slide-menu.active {
            right: 0;
        }

        .mobile-slide-menu .mobile-nav-links {
            display: flex;
            flex-direction: column;
            gap: 0.25rem;
        }

        .mobile-slide-menu .mobile-nav-links a {
            display: block;
            padding: 1rem 0;
            color: rgba(255,255,255,0.8);
            text-decoration: none;
            font-size: 1.1rem;
            font-weight: 500;
            border-bottom: 1px solid rgba(255,255,255,0.06);
            transition: all 0.2s ease;
        }

        .mobile-slide-menu .mobile-nav-links a:hover,
        .mobile-slide-menu .mobile-nav-links a:active {
            color: var(--accent, var(--gold, #c9a962));
            padding-left: 0.5rem;
        }

        .mobile-menu-cta {
            margin-top: 2rem;
        }

        .mobile-menu-cta a {
            display: block;
            width: 100%;
            padding: 1rem;
            background: var(--accent, var(--gold, #c9a962));
            color: #000 !important;
            text-align: center;
            text-decoration: none;
            font-weight: 600;
            font-size: 0.9rem;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            border-radius: 4px;
            transition: all 0.3s ease;
        }

        .mobile-menu-cta a:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 30px rgba(var(--accent-rgb, 201, 169, 98), 0.3);
        }

        .mobile-industries-section {
            margin-top: 1.5rem;
            padding-top: 1.5rem;
            border-top: 1px solid rgba(255,255,255,0.08);
        }

        .mobile-industries-title {
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 0.15em;
            color: rgba(255,255,255,0.4);
            margin-bottom: 1rem;
        }

        .mobile-industries-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 0.5rem;
        }

        .mobile-industries-grid a {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.6rem 0.75rem;
            color: rgba(255,255,255,0.6);
            text-decoration: none;
            font-size: 0.8rem;
            border-radius: 6px;
            transition: all 0.2s ease;
            background: rgba(255,255,255,0.03);
        }

        .mobile-industries-grid a:hover,
        .mobile-industries-grid a.active {
            background: rgba(255,255,255,0.08);
            color: #fff;
        }

        .mobile-industries-grid a .industry-icon {
            font-size: 0.9rem;
        }

        /* ===== MOBILE BREAKPOINT ===== */
        @media (max-width: 768px) {
            /* Show mobile elements */
            .mobile-menu-toggle,
            .mobile-menu-overlay,
            .mobile-slide-menu {
                display: flex;
            }

            .mobile-slide-menu {
                display: block;
            }

            /* Hide desktop elements */
            .nav-dropdown,
            .nav-links,
            .nav-cta,
            .header-cta {
                display: none !important;
            }

            /* Body scroll lock when menu open */
            body.menu-open {
                overflow: hidden;
            }

            /* Navigation refinements */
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

            /* Container padding */
            .container {
                padding: 0 1.25rem;
            }

            /* Hero Section - Premium Mobile */
            .hero {
                min-height: auto;
                padding: 5rem 0 3rem;
            }

            .hero-grid {
                display: flex;
                flex-direction: column;
                gap: 2.5rem;
                text-align: center;
            }

            .hero-content {
                order: 1;
            }

            .hero-visual {
                order: 2;
                width: 100%;
                max-width: 100%;
            }

            .hero-label,
            .hero-badge {
                font-size: 0.65rem;
                letter-spacing: 0.2em;
                margin-bottom: 1rem;
                display: inline-block;
            }

            .hero h1 {
                font-size: 1.85rem !important;
                line-height: 1.15 !important;
                margin-bottom: 1rem;
            }

            .hero-text,
            .hero-subtitle,
            .hero p {
                font-size: 0.95rem;
                line-height: 1.7;
                margin-bottom: 1.5rem;
                opacity: 0.85;
            }

            /* Hero Stats - Horizontal scroll on small screens */
            .hero-stats {
                display: flex;
                justify-content: center;
                gap: 2rem;
                padding: 1.5rem 0;
                margin-bottom: 1.5rem;
                flex-wrap: wrap;
            }

            .stat-item,
            .stat {
                text-align: center;
                min-width: 70px;
            }

            .stat-number {
                font-size: 2rem !important;
                line-height: 1.1;
            }

            .stat-label {
                font-size: 0.65rem;
                text-transform: uppercase;
                letter-spacing: 0.1em;
                opacity: 0.7;
                margin-top: 0.25rem;
            }

            /* Hero CTAs - Stacked */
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
                font-size: 0.8rem;
                text-align: center;
            }

            /* Browser Mockup */
            .browser-frame,
            .browser-mockup {
                border-radius: 10px;
                overflow: hidden;
                box-shadow: 0 25px 60px rgba(0,0,0,0.4);
            }

            .browser-bar,
            .browser-header {
                padding: 0.5rem 0.75rem;
            }

            .browser-dot {
                width: 8px;
                height: 8px;
            }

            .browser-frame img,
            .browser-mockup img {
                width: 100%;
                height: auto;
                display: block;
            }

            /* Hide floating elements on mobile */
            .floating-badge,
            .floating-testimonial,
            .floating-card {
                display: none;
            }

            /* Section Styles */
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
                font-size: 1.5rem !important;
                line-height: 1.2;
                margin-bottom: 0.75rem;
            }

            .section-subtitle {
                font-size: 0.9rem;
                line-height: 1.6;
                opacity: 0.8;
            }

            /* Cards Grid */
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
                border-radius: 10px;
            }

            .pain-number,
            .problem-number {
                font-size: 1.75rem;
                margin-bottom: 0.5rem;
            }

            .pain-card h3,
            .problem-card h3 {
                font-size: 1.05rem;
                margin-bottom: 0.5rem;
            }

            .pain-card p,
            .problem-card p {
                font-size: 0.85rem;
                line-height: 1.6;
                opacity: 0.8;
            }

            /* Solution Section */
            .solution-grid {
                display: flex;
                flex-direction: column;
                gap: 2.5rem;
            }

            .solution-content h2 {
                font-size: 1.5rem;
                text-align: center;
            }

            .solution-text {
                font-size: 0.9rem;
                text-align: center;
            }

            .solution-features {
                display: flex;
                flex-direction: column;
                gap: 0.75rem;
            }

            .solution-feature {
                display: flex;
                gap: 1rem;
                padding: 1rem;
                align-items: flex-start;
            }

            .feature-icon {
                width: 42px;
                height: 42px;
                flex-shrink: 0;
            }

            .feature-icon img {
                width: 18px;
                height: 18px;
            }

            .feature-content h4 {
                font-size: 0.95rem;
                margin-bottom: 0.25rem;
            }

            .feature-content p {
                font-size: 0.8rem;
                line-height: 1.5;
                opacity: 0.75;
            }

            .solution-visual {
                width: 100%;
            }

            .solution-image {
                width: 100%;
                border-radius: 8px;
            }

            .solution-stats {
                position: relative;
                bottom: auto;
                right: auto;
                margin-top: 1rem;
                display: grid;
                grid-template-columns: repeat(2, 1fr);
                gap: 1px;
            }

            .solution-stat {
                padding: 1rem;
                text-align: center;
            }

            .solution-stat-number {
                font-size: 1.5rem;
            }

            .solution-stat-label {
                font-size: 0.6rem;
            }

            /* Pricing Section */
            .pricing-card {
                padding: 2rem 1.5rem;
                border-radius: 12px;
            }

            .pricing-title {
                font-size: 1.25rem;
            }

            .pricing-subtitle {
                font-size: 0.85rem;
            }

            .pricing-number {
                font-size: 3rem;
            }

            .pricing-currency {
                font-size: 1.25rem;
            }

            .pricing-period {
                font-size: 0.8rem;
            }

            .pricing-features {
                margin: 1.5rem 0;
            }

            .pricing-features li {
                font-size: 0.85rem;
                padding: 0.75rem 0;
            }

            .pricing-cta {
                padding: 1rem;
                font-size: 0.85rem;
                border-radius: 6px;
            }

            /* Contact Form */
            .contact-section {
                padding: 3rem 0;
            }

            .contact-form-container {
                padding: 1.5rem;
                border-radius: 12px;
            }

            .contact-form-header h2 {
                font-size: 1.25rem;
            }

            .contact-form-header p {
                font-size: 0.85rem;
            }

            .form-row {
                display: flex;
                flex-direction: column;
                gap: 1rem;
            }

            .form-group label {
                font-size: 0.8rem;
                margin-bottom: 0.4rem;
            }

            .form-group input,
            .form-group select,
            .form-group textarea {
                padding: 0.9rem;
                font-size: 16px; /* Prevents iOS zoom */
                border-radius: 8px;
            }

            .form-submit {
                padding: 1rem;
                font-size: 0.9rem;
                border-radius: 8px;
                margin-top: 0.5rem;
            }

            .form-note {
                font-size: 0.75rem;
                text-align: center;
                margin-top: 1rem;
            }

            /* Final CTA */
            .final-cta {
                padding: 3rem 0;
                text-align: center;
            }

            .final-cta h2 {
                font-size: 1.4rem;
                margin-bottom: 0.75rem;
            }

            .final-cta p {
                font-size: 0.9rem;
                margin-bottom: 1.5rem;
            }

            /* Footer */
            footer {
                padding: 2rem 0;
                text-align: center;
            }

            footer p {
                font-size: 0.75rem;
            }

            /* Examples Grid (Main Page) */
            .examples-grid {
                display: grid;
                grid-template-columns: repeat(2, 1fr);
                gap: 0.75rem;
            }

            .example-card {
                border-radius: 8px;
                overflow: hidden;
            }

            .example-preview {
                aspect-ratio: 4/3;
            }

            .example-info {
                padding: 0.75rem;
            }

            .example-info h3 {
                font-size: 0.75rem;
                margin-bottom: 0.25rem;
            }

            .example-info p {
                font-size: 0.65rem;
            }

            .buy-btn {
                margin: 0 0.5rem 0.5rem;
                padding: 0.5rem;
                font-size: 0.7rem;
                border-radius: 4px;
            }
        }

        /* Extra small devices */
        @media (max-width: 380px) {
            .hero h1 {
                font-size: 1.6rem !important;
            }

            .section-title {
                font-size: 1.35rem !important;
            }

            .hero-stats {
                gap: 1.25rem;
            }

            .stat-number {
                font-size: 1.75rem !important;
            }

            .mobile-industries-grid {
                grid-template-columns: 1fr;
            }

            .examples-grid {
                grid-template-columns: 1fr;
            }
        }
"""

MOBILE_MENU_JS = """
    <script>
    (function() {
        // Create mobile menu elements if they don't exist
        if (!document.querySelector('.mobile-menu-toggle')) {
            const nav = document.querySelector('nav') || document.querySelector('header');
            if (!nav) return;

            const container = nav.querySelector('.container') || nav.querySelector('.header-content')?.parentElement;
            if (!container) return;

            // Create toggle button
            const toggle = document.createElement('button');
            toggle.className = 'mobile-menu-toggle';
            toggle.setAttribute('aria-label', 'Menu');
            toggle.innerHTML = '<span></span>';

            // Create overlay
            const overlay = document.createElement('div');
            overlay.className = 'mobile-menu-overlay';

            // Create slide menu
            const slideMenu = document.createElement('div');
            slideMenu.className = 'mobile-slide-menu';

            // Get CTA link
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

            let industriesHTML = industries.map(ind => {
                const isActive = currentPath === ind.path ? ' active' : '';
                return `<a href="/${ind.path}/"${isActive ? ' class="active"' : ''}><span class="industry-icon">${ind.icon}</span>${ind.name}</a>`;
            }).join('');

            slideMenu.innerHTML = `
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
            `;

            // Append elements
            const innerContainer = container.querySelector('.container') || container;
            innerContainer.appendChild(toggle);
            document.body.appendChild(overlay);
            document.body.appendChild(slideMenu);

            // Event listeners
            function openMenu() {
                toggle.classList.add('active');
                overlay.classList.add('active');
                slideMenu.classList.add('active');
                document.body.classList.add('menu-open');
            }

            function closeMenu() {
                toggle.classList.remove('active');
                overlay.classList.remove('active');
                slideMenu.classList.remove('active');
                document.body.classList.remove('menu-open');
            }

            toggle.addEventListener('click', function() {
                if (slideMenu.classList.contains('active')) {
                    closeMenu();
                } else {
                    openMenu();
                }
            });

            overlay.addEventListener('click', closeMenu);

            // Close menu on link click
            slideMenu.querySelectorAll('a').forEach(link => {
                link.addEventListener('click', function() {
                    closeMenu();
                });
            });

            // Close on escape key
            document.addEventListener('keydown', function(e) {
                if (e.key === 'Escape') closeMenu();
            });
        }
    })();
    </script>
"""


def add_premium_mobile(filepath):
    """Add premium mobile CSS and JS to a page"""
    if not os.path.exists(filepath):
        print(f"Not found: {filepath}")
        return False

    with open(filepath, 'r') as f:
        content = f.read()

    # Check if already has premium mobile
    if 'PREMIUM MOBILE EXPERIENCE' in content:
        print(f"Already has premium mobile: {filepath}")
        return True

    # Remove old mobile CSS if present
    content = re.sub(r'/\* =+ MOBILE RESPONSIVE =+.*?(?=\n\s*</style>)', '', content, flags=re.DOTALL)
    content = re.sub(r'/\* =+\s*COMPREHENSIVE MOBILE.*?(?=\n\s*</style>)', '', content, flags=re.DOTALL)

    # Add premium mobile CSS before </style>
    if '</style>' in content:
        content = content.replace('</style>', PREMIUM_MOBILE_CSS + '\n    </style>', 1)

    # Add mobile menu JS before </body>
    if MOBILE_MENU_JS.strip() not in content and '</body>' in content:
        content = content.replace('</body>', MOBILE_MENU_JS + '\n</body>')

    with open(filepath, 'w') as f:
        f.write(content)

    print(f"Added premium mobile: {filepath}")
    return True


def main():
    print("Adding premium mobile experience to all pages...\n")

    base_dir = "/Users/blackhat01/web-design-landing"

    # Main page
    add_premium_mobile(f"{base_dir}/index.html")

    # All industry pages
    industries = [
        "roofer", "lawyer", "doctor", "aesthetician", "accountant",
        "dentist", "real-estate", "plumber", "hvac", "personal-trainer",
        "restaurant", "wedding-photographer", "auto-repair", "chiropractor",
        "financial-advisor"
    ]

    for industry in industries:
        add_premium_mobile(f"{base_dir}/{industry}/index.html")

    print("\nPremium mobile experience added to all pages!")


if __name__ == "__main__":
    main()
