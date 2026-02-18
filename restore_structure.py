#!/usr/bin/env python3
"""
Restore proper HTML structure for all pages that were broken by the dropdown script.
"""

import os
import re

INDUSTRIES = [
    ("roofer", "Roofer", "🏠", "Request Quote", "See Our Work", "Roofing contractor website example", "$12K", "Avg. Project"),
    ("lawyer", "Lawyer", "⚖️", "Request Consultation", "Learn More", "Law firm website example", "$47K", "Avg. Client Value"),
    ("doctor", "Doctor", "🩺", "Book Appointment", "Learn More", "Medical practice website example", "4.9★", "Patient Rating"),
    ("aesthetician", "Aesthetician", "✨", "Book Now", "View Services", "Aesthetician website example", "$280", "Avg. Service"),
    ("accountant", "Accountant", "📊", "Get Started", "Learn More", "Accounting firm website example", "$3.2K", "Avg. Client"),
    ("dentist", "Dentist", "🦷", "Schedule Visit", "Learn More", "Dental practice website example", "$1.8K", "Avg. Patient"),
    ("real-estate", "Real Estate", "🏡", "Get Started", "View Listings", "Real estate website example", "$18K", "Avg. Commission"),
    ("plumber", "Plumber", "🔧", "Get Quote", "Our Services", "Plumbing company website example", "$450", "Avg. Job"),
    ("hvac", "HVAC", "❄️", "Get Estimate", "Our Services", "HVAC company website example", "$8K", "Avg. Install"),
    ("personal-trainer", "Personal Trainer", "💪", "Start Training", "Programs", "Personal trainer website example", "$200", "Per Client/Mo"),
    ("restaurant", "Restaurant", "🍽️", "Get Your Free Quote", "See Features", "Restaurant website example", "$65", "Avg. Check"),
    ("wedding-photographer", "Wedding Photographer", "📸", "Check Availability", "View Portfolio", "Wedding photographer website example", "$4.5K", "Avg. Booking"),
    ("auto-repair", "Auto Repair", "🚗", "Get Your System", "See Pricing", "Auto repair shop website example", "$380", "Avg. Repair"),
    ("chiropractor", "Chiropractor", "🦴", "Book Appointment", "Learn More", "Chiropractic website example", "$150", "Per Visit"),
    ("financial-advisor", "Financial Advisor", "💰", "Schedule Consultation", "Learn More", "Financial advisor website example", "$2.1M", "Avg. AUM"),
]

def generate_dropdown_html(current_industry=None):
    """Generate the dropdown HTML"""
    links = []
    for path, name, icon, *rest in INDUSTRIES:
        href = f"/{path}/"
        active_class = ' class="active"' if path == current_industry else ''
        links.append(f'<a href="{href}"{active_class}><span class="industry-icon">{icon}</span>{name}</a>')

    return f'''<div class="nav-dropdown">
                    <button class="nav-dropdown-trigger">
                        Service Industries
                        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
                    </button>
                    <div class="nav-dropdown-menu">
                        <div class="nav-dropdown-grid">
                            {chr(10).join('                            ' + link for link in links)}
                        </div>
                    </div>
                </div>'''


def fix_industry_page(industry_path, industry_name, icon, btn1_text, btn2_text, img_alt, badge_num, badge_text):
    """Fix an industry page HTML structure"""
    filepath = f"/Users/blackhat01/web-design-landing/{industry_path}/index.html"

    if not os.path.exists(filepath):
        print(f"Not found: {filepath}")
        return

    with open(filepath, 'r') as f:
        content = f.read()

    # Check if structure is already correct (has proper </nav> followed by hero section)
    if re.search(r'</nav>\s*\n\s*<section class="hero">', content):
        print(f"Already correct: {filepath}")
        return

    dropdown_html = generate_dropdown_html(industry_path)

    # The broken pattern: nav opens but never closes properly, hero content is inside
    # We need to find and replace the entire broken nav + hero structure

    # Pattern to match the broken structure
    broken_pattern = r'<nav>.*?<div class="nav-dropdown">.*?</div>\s*</div>\s*</div>.*?<div class="hero-ctas">.*?</div>.*?<div class="hero-visual">.*?</div>\s*</div>\s*</div>\s*</section>'

    # Build the correct structure
    correct_nav = f'''<nav>
        <div class="container">
            <a href="/" class="logo"><img src="/assets/logo.png" alt="Advanced Marketing"></a>
            {dropdown_html}
            <a href="#contact" class="nav-cta">{btn1_text}</a>
        </div>
    </nav>

    <section class="hero">
        <div class="container">
            <div class="hero-grid">
                <div class="hero-content">
                    <span class="hero-label">Websites for {industry_name}s</span>
                    <h1>Professional Websites That<br><em>Convert Clients</em></h1>
                    <p class="hero-text">Get a stunning website designed specifically for {industry_name.lower()}s, complete with lead capture, booking integration, and conversion optimization.</p>
                    <div class="hero-stats">
                        <div class="stat-item">
                            <div class="stat-number">89%</div>
                            <div class="stat-label">More Leads</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-number">14</div>
                            <div class="stat-label">Day Launch</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-number">3.2x</div>
                            <div class="stat-label">ROI Average</div>
                        </div>
                    </div>
                    <div class="hero-ctas">
                        <a href="#contact" class="btn btn-primary">{btn1_text}</a>
                        <a href="#solution" class="btn btn-secondary">{btn2_text}</a>
                    </div>
                </div>
                <div class="hero-visual">
                    <div class="browser-frame">
                        <div class="browser-bar">
                            <div class="browser-dot"></div>
                            <div class="browser-dot"></div>
                            <div class="browser-dot"></div>
                        </div>
                        <img src="/screenshots/{industry_path}.png" alt="{img_alt}">
                    </div>
                    <div class="floating-badge">
                        <div class="floating-badge-number">{badge_num}</div>
                        <div class="floating-badge-text">{badge_text}</div>
                    </div>
                </div>
            </div>
        </div>
    </section>'''

    # Try to replace the broken structure
    if re.search(broken_pattern, content, re.DOTALL):
        content = re.sub(broken_pattern, correct_nav, content, flags=re.DOTALL)
    else:
        # Alternative: find just the <nav> section and everything up to pain-points section
        alt_pattern = r'<nav>.*?(?=<section class="pain-points">)'
        if re.search(alt_pattern, content, re.DOTALL):
            content = re.sub(alt_pattern, correct_nav + '\n\n    ', content, flags=re.DOTALL)
        else:
            print(f"Could not find pattern to fix: {filepath}")
            return

    with open(filepath, 'w') as f:
        f.write(content)

    print(f"Fixed: {filepath}")


def main():
    print("Restoring proper HTML structure for all pages...\n")

    for industry_data in INDUSTRIES:
        fix_industry_page(*industry_data)

    print("\nAll pages restored!")


if __name__ == "__main__":
    main()
