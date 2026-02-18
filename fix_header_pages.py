#!/usr/bin/env python3
"""
Fix pages that use <header> instead of <nav> structure
"""

import os
import re

HEADER_PAGES = {
    "auto-repair": ("Auto Repair", "🚗", "Get Your System", "See Pricing"),
    "chiropractor": ("Chiropractor", "🦴", "Book Appointment", "Learn More"),
    "financial-advisor": ("Financial Advisor", "💰", "Schedule Consultation", "Learn More"),
}

INDUSTRIES = [
    ("roofer", "Roofer", "🏠"),
    ("lawyer", "Lawyer", "⚖️"),
    ("doctor", "Doctor", "🩺"),
    ("aesthetician", "Aesthetician", "✨"),
    ("accountant", "Accountant", "📊"),
    ("dentist", "Dentist", "🦷"),
    ("real-estate", "Real Estate", "🏡"),
    ("plumber", "Plumber", "🔧"),
    ("hvac", "HVAC", "❄️"),
    ("personal-trainer", "Personal Trainer", "💪"),
    ("restaurant", "Restaurant", "🍽️"),
    ("wedding-photographer", "Wedding Photographer", "📸"),
    ("auto-repair", "Auto Repair", "🚗"),
    ("chiropractor", "Chiropractor", "🦴"),
    ("financial-advisor", "Financial Advisor", "💰"),
]

def generate_dropdown_html(current_industry=None):
    links = []
    for path, name, icon in INDUSTRIES:
        active_class = ' class="active"' if path == current_industry else ''
        links.append(f'<a href="/{path}/"{active_class}><span class="industry-icon">{icon}</span>{name}</a>')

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


def fix_page(industry_path, industry_name, icon, btn1, btn2):
    filepath = f"/Users/blackhat01/web-design-landing/{industry_path}/index.html"

    if not os.path.exists(filepath):
        print(f"Not found: {filepath}")
        return

    with open(filepath, 'r') as f:
        content = f.read()

    # Check if already correct
    if re.search(r'</header>\s*\n\s*<section class="hero">', content):
        print(f"Already correct: {filepath}")
        return

    dropdown = generate_dropdown_html(industry_path)

    # Find and replace the broken header section
    # Pattern: from <header> to just before <section class="pain-points">
    pattern = r'<header>.*?(?=<section class="pain-points">)'

    correct_header = f'''<header>
        <div class="container">
            <div class="header-content">
                <a href="/">
                    <img src="/assets/logo.png" alt="Advanced Marketing" class="logo">
                </a>
                {dropdown}
                <a href="#contact" class="header-cta">{btn1}</a>
            </div>
        </div>
    </header>

    <section class="hero">
        <div class="container">
            <div class="hero-grid">
                <div class="hero-content">
                    <span class="hero-badge">{industry_name} Websites</span>
                    <h1>Professional Websites That<br><em>Convert Clients</em></h1>
                    <p class="hero-subtitle">Get a stunning website designed specifically for {industry_name.lower()}s, complete with lead capture and conversion optimization.</p>
                    <div class="hero-ctas">
                        <a href="#contact" class="cta-primary">
                            {btn1}
                            <img src="https://api.iconify.design/mdi:arrow-right.svg" alt="" style="width: 20px; filter: brightness(0) invert(1);">
                        </a>
                        <a href="#pricing" class="cta-secondary">{btn2}</a>
                    </div>
                </div>
                <div class="hero-visual">
                    <div class="browser-mockup">
                        <div class="browser-header">
                            <div class="browser-dot red"></div>
                            <div class="browser-dot yellow"></div>
                            <div class="browser-dot green"></div>
                        </div>
                        <img src="/screenshots/{industry_path}.png" alt="{industry_name} Website Example">
                    </div>
                </div>
            </div>
        </div>
    </section>

    '''

    if re.search(pattern, content, re.DOTALL):
        content = re.sub(pattern, correct_header, content, flags=re.DOTALL)
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Fixed: {filepath}")
    else:
        print(f"Pattern not found: {filepath}")


def main():
    print("Fixing header-style pages...\n")

    for industry_path, (name, icon, btn1, btn2) in HEADER_PAGES.items():
        fix_page(industry_path, name, icon, btn1, btn2)

    print("\nDone!")


if __name__ == "__main__":
    main()
