#!/usr/bin/env python3
"""
Comprehensive mobile responsive fix for all landing pages
Optimized for iPhone 14 Pro Max (430x932)
"""

import os
import re

# Comprehensive mobile CSS to inject
MOBILE_CSS = """
        /* ============================================
           COMPREHENSIVE MOBILE RESPONSIVE STYLES
           iPhone 14 Pro Max Optimized (430px)
           ============================================ */

        /* Mobile Navigation */
        @media (max-width: 768px) {
            .container {
                padding: 0 1.25rem;
            }

            nav, header {
                padding: 0.75rem 0;
            }

            .logo img,
            .header-content .logo,
            nav .logo img {
                max-height: 36px !important;
                max-width: 140px !important;
            }

            .nav-links {
                display: none !important;
            }

            .nav-cta, .header-cta {
                padding: 0.6rem 1rem !important;
                font-size: 0.75rem !important;
            }

            .nav-dropdown {
                display: none !important;
            }
        }

        /* Mobile Hero Section */
        @media (max-width: 768px) {
            .hero {
                min-height: auto !important;
                padding: 5rem 0 3rem !important;
            }

            .hero .container,
            .hero-grid {
                display: flex !important;
                flex-direction: column !important;
                grid-template-columns: 1fr !important;
                gap: 2rem !important;
                text-align: center;
            }

            .hero-content {
                order: 1;
            }

            .hero-visual {
                order: 2;
                max-width: 100% !important;
                margin: 0 auto;
            }

            .hero h1 {
                font-size: 2rem !important;
                line-height: 1.1 !important;
                margin-bottom: 1rem !important;
            }

            .hero-badge, .hero-label {
                font-size: 0.7rem !important;
                padding: 0.4rem 0.75rem !important;
                margin-bottom: 1rem !important;
            }

            .hero-text, .hero-subtitle, .hero p {
                font-size: 0.95rem !important;
                margin-bottom: 1.5rem !important;
                max-width: 100% !important;
            }

            .hero-stats {
                display: flex !important;
                flex-direction: row !important;
                flex-wrap: wrap !important;
                justify-content: center !important;
                gap: 1.5rem !important;
                margin-bottom: 1.5rem !important;
            }

            .stat, .stat-item {
                text-align: center !important;
                min-width: 80px;
            }

            .stat-number {
                font-size: 1.75rem !important;
            }

            .stat-label {
                font-size: 0.7rem !important;
            }

            .hero-ctas {
                display: flex !important;
                flex-direction: column !important;
                gap: 0.75rem !important;
                width: 100%;
            }

            .hero-ctas .btn,
            .hero-ctas a {
                width: 100% !important;
                justify-content: center !important;
                padding: 0.9rem 1.5rem !important;
                font-size: 0.9rem !important;
            }

            /* Browser mockup / visual */
            .browser-mockup, .browser-frame {
                border-radius: 8px !important;
            }

            .browser-header, .browser-bar {
                padding: 0.5rem 0.75rem !important;
            }

            .browser-dot {
                width: 8px !important;
                height: 8px !important;
            }

            .browser-content {
                padding: 1rem !important;
                min-height: 180px !important;
            }

            .floating-testimonial, .floating-card {
                display: none !important;
            }
        }

        /* Mobile Sections General */
        @media (max-width: 768px) {
            section {
                padding: 3rem 0 !important;
            }

            .section-label {
                font-size: 0.65rem !important;
                margin-bottom: 0.5rem !important;
            }

            .section-title {
                font-size: 1.5rem !important;
                margin-bottom: 0.75rem !important;
            }

            .section-subtitle {
                font-size: 0.9rem !important;
                max-width: 100% !important;
            }

            .problems-header,
            .section-header,
            .examples-header,
            .pricing-header,
            .process-header,
            .faq-header {
                margin-bottom: 2rem !important;
                text-align: center !important;
            }
        }

        /* Mobile Cards & Grids */
        @media (max-width: 768px) {
            .problems-grid,
            .solution-features,
            .testimonials-grid,
            .pricing-grid,
            .faq-grid,
            .process-steps,
            .features-grid,
            .pain-grid {
                display: flex !important;
                flex-direction: column !important;
                gap: 1rem !important;
            }

            .problem-card,
            .feature-card,
            .testimonial-card,
            .pricing-card,
            .faq-item,
            .solution-card,
            .pain-card {
                padding: 1.25rem !important;
                border-radius: 12px !important;
            }

            .problem-icon,
            .feature-icon,
            .pain-icon {
                width: 40px !important;
                height: 40px !important;
                margin-bottom: 0.75rem !important;
            }

            .problem-icon img,
            .feature-icon img,
            .pain-icon img {
                width: 20px !important;
                height: 20px !important;
            }

            .problem-card h3,
            .feature-card h3,
            .pain-card h3 {
                font-size: 1rem !important;
                margin-bottom: 0.5rem !important;
            }

            .problem-card p,
            .feature-card p,
            .pain-card p {
                font-size: 0.85rem !important;
                line-height: 1.5 !important;
            }

            .feature-number {
                font-size: 1.75rem !important;
            }
        }

        /* Mobile Solution Section */
        @media (max-width: 768px) {
            .solution-header,
            .solution-grid {
                display: flex !important;
                flex-direction: column !important;
                gap: 2rem !important;
            }

            .before-after {
                border-radius: 12px !important;
            }

            .ba-header,
            .ba-content {
                display: flex !important;
                flex-direction: column !important;
            }

            .ba-label {
                padding: 0.75rem !important;
                font-size: 0.7rem !important;
            }

            .ba-side {
                padding: 1rem !important;
            }

            .ba-side.before {
                border-right: none !important;
                border-bottom: 1px solid var(--border, rgba(255,255,255,0.1)) !important;
            }

            .ba-item {
                font-size: 0.8rem !important;
                padding: 0.5rem 0 !important;
            }

            .solution-visual {
                display: flex !important;
                flex-direction: column !important;
                gap: 1rem !important;
            }

            .solution-card:nth-child(2) {
                transform: none !important;
            }

            .solution-feature {
                gap: 0.75rem !important;
            }

            .solution-content h2 {
                font-size: 1.5rem !important;
            }

            .solution-text {
                font-size: 0.9rem !important;
            }
        }

        /* Mobile Testimonials */
        @media (max-width: 768px) {
            .testimonial-card.featured {
                grid-row: auto !important;
            }

            .tc-stars {
                font-size: 0.85rem !important;
            }

            .tc-quote {
                font-size: 0.9rem !important;
                line-height: 1.6 !important;
            }

            .testimonial-card.featured .tc-quote {
                font-size: 0.95rem !important;
            }

            .tc-result {
                padding: 0.75rem !important;
            }

            .tc-result-number {
                font-size: 1.5rem !important;
            }

            .tc-avatar {
                width: 40px !important;
                height: 40px !important;
            }

            .tc-info h4 {
                font-size: 0.85rem !important;
            }

            .tc-info p {
                font-size: 0.7rem !important;
            }
        }

        /* Mobile Examples Gallery */
        @media (max-width: 768px) {
            .examples-grid {
                display: grid !important;
                grid-template-columns: repeat(2, 1fr) !important;
                gap: 0.75rem !important;
            }

            .example-card {
                border-radius: 10px !important;
            }

            .example-preview {
                aspect-ratio: 4/3 !important;
            }

            .example-info {
                padding: 0.75rem !important;
            }

            .example-info h3 {
                font-size: 0.8rem !important;
            }

            .example-info p {
                font-size: 0.65rem !important;
            }

            .buy-btn {
                margin: 0 0.75rem 0.75rem !important;
                padding: 0.5rem !important;
                font-size: 0.7rem !important;
                width: calc(100% - 1.5rem) !important;
            }
        }

        /* Mobile Process Steps */
        @media (max-width: 768px) {
            .process-steps::before {
                display: none !important;
            }

            .step-number {
                width: 60px !important;
                height: 60px !important;
                font-size: 1.25rem !important;
                margin-bottom: 1rem !important;
            }

            .process-step h3 {
                font-size: 1rem !important;
            }

            .process-step p {
                font-size: 0.85rem !important;
            }

            .timeline-badge {
                font-size: 0.65rem !important;
                padding: 0.25rem 0.5rem !important;
            }
        }

        /* Mobile Pricing */
        @media (max-width: 768px) {
            .pricing-card {
                padding: 1.5rem !important;
            }

            .pricing-card.featured {
                transform: none !important;
            }

            .pricing-card.featured::before {
                font-size: 0.6rem !important;
                padding: 0.3rem 0.75rem !important;
            }

            .pricing-tier {
                font-size: 0.7rem !important;
            }

            .pricing-name {
                font-size: 1.15rem !important;
            }

            .pricing-number {
                font-size: 2.5rem !important;
            }

            .pricing-currency {
                font-size: 1rem !important;
            }

            .pricing-period {
                font-size: 0.8rem !important;
            }

            .pricing-desc {
                font-size: 0.8rem !important;
            }

            .pricing-features li {
                font-size: 0.8rem !important;
                padding: 0.4rem 0 !important;
            }

            .pricing-cta {
                padding: 0.85rem !important;
                font-size: 0.85rem !important;
            }

            .pricing-guarantee {
                padding: 1rem !important;
                margin-top: 2rem !important;
            }

            .pricing-guarantee p {
                font-size: 0.8rem !important;
            }
        }

        /* Mobile FAQ */
        @media (max-width: 768px) {
            .faq-item {
                padding: 1rem 1.25rem !important;
            }

            .faq-question h3 {
                font-size: 0.9rem !important;
            }

            .faq-icon {
                width: 20px !important;
                height: 20px !important;
                font-size: 1rem !important;
            }

            .faq-answer p {
                font-size: 0.8rem !important;
            }

            .faq-item.active .faq-answer {
                max-height: 300px !important;
            }
        }

        /* Mobile Contact/CTA Section */
        @media (max-width: 768px) {
            .final-cta, .contact-section {
                padding: 3rem 0 !important;
            }

            .cta-content h2 {
                font-size: 1.4rem !important;
            }

            .cta-content p {
                font-size: 0.9rem !important;
            }

            .urgency-badge {
                font-size: 0.75rem !important;
                padding: 0.5rem 1rem !important;
            }

            .form-container,
            .contact-form-container {
                padding: 1.5rem !important;
                border-radius: 16px !important;
            }

            .form-row {
                display: flex !important;
                flex-direction: column !important;
                gap: 1rem !important;
            }

            .form-group label {
                font-size: 0.8rem !important;
            }

            .form-group input,
            .form-group select,
            .form-group textarea {
                padding: 0.85rem !important;
                font-size: 0.9rem !important;
                border-radius: 8px !important;
            }

            .form-group textarea {
                min-height: 100px !important;
            }

            .form-submit {
                padding: 1rem !important;
                font-size: 0.95rem !important;
            }

            .form-note {
                font-size: 0.75rem !important;
            }

            .contact-form-header h2 {
                font-size: 1.25rem !important;
            }

            .contact-form-header p {
                font-size: 0.85rem !important;
            }
        }

        /* Mobile Footer */
        @media (max-width: 768px) {
            footer {
                padding: 2rem 0 !important;
            }

            footer .container {
                display: flex !important;
                flex-direction: column !important;
                gap: 1.5rem !important;
                text-align: center !important;
            }

            .footer-brand {
                display: flex !important;
                flex-direction: column !important;
                align-items: center !important;
                gap: 0.5rem !important;
            }

            .footer-logo img {
                max-height: 35px !important;
            }

            .footer-copy {
                font-size: 0.75rem !important;
            }

            .footer-links {
                display: flex !important;
                flex-wrap: wrap !important;
                justify-content: center !important;
                gap: 1rem !important;
            }

            .footer-links a {
                font-size: 0.8rem !important;
            }
        }

        /* Extra small devices (iPhone SE) */
        @media (max-width: 375px) {
            .hero h1 {
                font-size: 1.6rem !important;
            }

            .section-title {
                font-size: 1.3rem !important;
            }

            .examples-grid {
                grid-template-columns: 1fr !important;
            }

            .hero-stats {
                gap: 1rem !important;
            }

            .stat-number {
                font-size: 1.5rem !important;
            }
        }
"""

def add_mobile_css_to_page(filepath):
    """Add mobile CSS to a page if not already present"""
    if not os.path.exists(filepath):
        print(f"Not found: {filepath}")
        return False

    with open(filepath, 'r') as f:
        content = f.read()

    # Check if our mobile CSS is already added (look for the unique comment)
    if 'COMPREHENSIVE MOBILE RESPONSIVE STYLES' in content:
        print(f"Already has mobile CSS: {filepath}")
        return True

    # Find the </style> tag and insert mobile CSS before it
    if '</style>' in content:
        content = content.replace('</style>', MOBILE_CSS + '\n    </style>', 1)

        with open(filepath, 'w') as f:
            f.write(content)

        print(f"Added mobile CSS: {filepath}")
        return True
    else:
        print(f"No </style> tag found: {filepath}")
        return False


def main():
    print("Adding comprehensive mobile responsive CSS to all pages...\n")

    base_dir = "/Users/blackhat01/web-design-landing"

    # Main index page
    add_mobile_css_to_page(f"{base_dir}/index.html")

    # All industry pages
    industries = [
        "roofer", "lawyer", "doctor", "aesthetician", "accountant",
        "dentist", "real-estate", "plumber", "hvac", "personal-trainer",
        "restaurant", "wedding-photographer", "auto-repair", "chiropractor",
        "financial-advisor"
    ]

    for industry in industries:
        add_mobile_css_to_page(f"{base_dir}/{industry}/index.html")

    print("\nMobile responsive CSS added to all pages!")


if __name__ == "__main__":
    main()
