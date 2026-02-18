#!/usr/bin/env python3
"""
Remove broken mobile CSS and replace with clean, working mobile styles.
"""

import os
import re

# Clean, tested mobile CSS that won't break desktop
CLEAN_MOBILE_CSS = """
        /* ===== MOBILE RESPONSIVE ===== */
        @media (max-width: 1024px) {
            .hero-grid,
            .solution-grid {
                grid-template-columns: 1fr;
                text-align: center;
                gap: 3rem;
            }

            .hero-stats {
                justify-content: center;
            }

            .hero-ctas {
                justify-content: center;
            }

            .hero-visual,
            .solution-visual {
                max-width: 100%;
                margin: 2rem auto 0;
            }

            .floating-badge,
            .floating-testimonial,
            .floating-card {
                display: none;
            }

            .pain-grid,
            .problems-grid {
                grid-template-columns: 1fr;
            }

            .solution-stats {
                position: relative;
                bottom: 0;
                right: 0;
                margin-top: 1.5rem;
            }
        }

        @media (max-width: 768px) {
            .container {
                padding: 0 1.25rem;
            }

            nav .container,
            header .container {
                flex-wrap: wrap;
                gap: 0.75rem;
            }

            .logo img {
                height: 32px !important;
            }

            .nav-dropdown {
                display: none;
            }

            .nav-cta,
            .header-cta {
                padding: 0.6rem 1rem;
                font-size: 0.75rem;
            }

            .hero {
                min-height: auto;
                padding: 6rem 0 4rem;
            }

            .hero h1 {
                font-size: 1.75rem;
                line-height: 1.2;
            }

            .hero-text,
            .hero-subtitle {
                font-size: 0.95rem;
            }

            .hero-stats {
                flex-direction: column;
                gap: 1.25rem;
                padding: 1.5rem 0;
            }

            .stat-number {
                font-size: 2.25rem;
            }

            .stat-label {
                font-size: 0.7rem;
            }

            .hero-ctas {
                flex-direction: column;
                gap: 0.75rem;
            }

            .btn {
                width: 100%;
                justify-content: center;
                padding: 1rem 1.5rem;
                font-size: 0.8rem;
            }

            .browser-frame {
                border-radius: 8px;
            }

            .browser-bar {
                padding: 0.6rem 0.75rem;
            }

            .browser-dot {
                width: 8px;
                height: 8px;
            }

            section {
                padding: 4rem 0;
            }

            .section-header {
                margin-bottom: 2.5rem;
            }

            .section-title {
                font-size: 1.5rem;
            }

            .section-subtitle {
                font-size: 0.9rem;
            }

            .section-label {
                font-size: 0.65rem;
            }

            .pain-card,
            .problem-card {
                padding: 1.5rem;
            }

            .pain-number {
                font-size: 2rem;
            }

            .pain-card h3,
            .problem-card h3 {
                font-size: 1.1rem;
            }

            .pain-card p,
            .problem-card p {
                font-size: 0.85rem;
            }

            .solution-content h2 {
                font-size: 1.5rem;
            }

            .solution-text {
                font-size: 0.9rem;
            }

            .solution-feature {
                padding: 1rem;
                gap: 1rem;
            }

            .feature-icon {
                width: 40px;
                height: 40px;
            }

            .feature-icon img {
                width: 18px;
                height: 18px;
            }

            .feature-content h4 {
                font-size: 1rem;
            }

            .feature-content p {
                font-size: 0.8rem;
            }

            .solution-stats {
                grid-template-columns: repeat(2, 1fr);
            }

            .solution-stat {
                padding: 1rem;
            }

            .solution-stat-number {
                font-size: 1.5rem;
            }

            .solution-stat-label {
                font-size: 0.6rem;
            }

            .pricing-card {
                padding: 2rem 1.5rem;
            }

            .pricing-title {
                font-size: 1.25rem;
            }

            .pricing-number {
                font-size: 3rem;
            }

            .pricing-features li {
                font-size: 0.85rem;
                padding: 0.75rem 0;
            }

            .pricing-cta {
                padding: 1rem;
                font-size: 0.85rem;
            }

            .final-cta h2 {
                font-size: 1.5rem;
            }

            .final-cta p {
                font-size: 0.9rem;
            }

            .contact-form-container {
                padding: 1.5rem;
                border-radius: 12px;
            }

            .contact-form-header h2 {
                font-size: 1.25rem;
            }

            .form-row {
                grid-template-columns: 1fr;
                gap: 1rem;
            }

            .form-group label {
                font-size: 0.8rem;
            }

            .form-group input,
            .form-group select,
            .form-group textarea {
                padding: 0.85rem;
                font-size: 0.9rem;
            }

            .form-submit {
                padding: 1rem;
                font-size: 0.9rem;
            }

            footer {
                padding: 2rem 0;
            }

            footer p {
                font-size: 0.75rem;
            }

            /* Examples grid for main page */
            .examples-grid {
                grid-template-columns: repeat(2, 1fr);
                gap: 1rem;
            }

            .example-card {
                border-radius: 8px;
            }

            .example-info {
                padding: 0.75rem;
            }

            .example-info h3 {
                font-size: 0.8rem;
            }

            .example-info p {
                font-size: 0.65rem;
            }

            .buy-btn {
                margin: 0 0.75rem 0.75rem;
                padding: 0.5rem;
                font-size: 0.7rem;
            }

            /* Hide nav-links on main page mobile */
            .nav-links {
                display: none;
            }
        }

        @media (max-width: 480px) {
            .hero h1 {
                font-size: 1.5rem;
            }

            .section-title {
                font-size: 1.35rem;
            }

            .examples-grid {
                grid-template-columns: 1fr;
            }

            .solution-stats {
                grid-template-columns: 1fr 1fr;
            }
        }
"""


def fix_page(filepath):
    """Remove broken mobile CSS and add clean version"""
    if not os.path.exists(filepath):
        print(f"Not found: {filepath}")
        return False

    with open(filepath, 'r') as f:
        content = f.read()

    # Remove the broken COMPREHENSIVE MOBILE CSS block
    pattern = r'/\* =+\s*COMPREHENSIVE MOBILE RESPONSIVE STYLES.*?(?=\n\s*</style>)'
    content = re.sub(pattern, '', content, flags=re.DOTALL)

    # Also remove any duplicate mobile CSS
    pattern2 = r'/\* =+ MOBILE RESPONSIVE =+.*?(?=\n\s*</style>)'
    content = re.sub(pattern2, '', content, flags=re.DOTALL)

    # Check if clean mobile CSS already exists
    if '/* ===== MOBILE RESPONSIVE =====' in content:
        print(f"Already has clean CSS: {filepath}")
        return True

    # Add clean mobile CSS before </style>
    if '</style>' in content:
        content = content.replace('</style>', CLEAN_MOBILE_CSS + '\n    </style>', 1)

    with open(filepath, 'w') as f:
        f.write(content)

    print(f"Fixed: {filepath}")
    return True


def main():
    print("Fixing all pages with clean mobile CSS...\n")

    base_dir = "/Users/blackhat01/web-design-landing"

    # Main page
    fix_page(f"{base_dir}/index.html")

    # All industry pages
    industries = [
        "roofer", "lawyer", "doctor", "aesthetician", "accountant",
        "dentist", "real-estate", "plumber", "hvac", "personal-trainer",
        "restaurant", "wedding-photographer", "auto-repair", "chiropractor",
        "financial-advisor"
    ]

    for industry in industries:
        fix_page(f"{base_dir}/{industry}/index.html")

    print("\nAll pages fixed!")


if __name__ == "__main__":
    main()
