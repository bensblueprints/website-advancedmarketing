#!/usr/bin/env python3
"""
Fix the main index.html page structure
"""

import re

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

def generate_dropdown_html():
    links = []
    for path, name, icon in INDUSTRIES:
        links.append(f'<a href="/{path}/"><span class="industry-icon">{icon}</span>{name}</a>')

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


def fix_main_page():
    filepath = "/Users/blackhat01/web-design-landing/index.html"

    with open(filepath, 'r') as f:
        content = f.read()

    dropdown = generate_dropdown_html()

    # Pattern to match from <nav to just before <section class="problems">
    pattern = r'<!-- Navigation -->\s*<nav id="navbar">.*?(?=<!-- SECTION 2: PROBLEM/AGITATION -->)'

    correct_structure = f'''<!-- Navigation -->
    <nav id="navbar">
        <div class="container">
            <a href="https://advancedmarketing.co" class="logo"><img src="./assets/logo.png" alt="Advanced Marketing"></a>
            <div class="nav-links">
                {dropdown}
                <a href="#examples">Examples</a>
                <a href="#process">Process</a>
                <a href="#pricing">Pricing</a>
                <a href="#faq">FAQ</a>
            </div>
            <a href="#contact" class="nav-cta">Get Started</a>
        </div>
    </nav>

    <!-- SECTION 1: HERO -->
    <section class="hero">
        <div class="container">
            <div class="hero-content">
                <span class="hero-badge">Professional Web Design</span>
                <h1>Websites That Actually <em>Convert</em></h1>
                <p class="hero-subtitle">Stop losing customers to outdated websites. Get a professional, high-converting site designed specifically for your industry.</p>
                <div class="hero-ctas">
                    <a href="#contact" class="btn btn-primary">Get Your Free Quote</a>
                    <a href="#process" class="btn btn-secondary">See How It Works</a>
                </div>
            </div>

            <div class="hero-visual">
                <div class="browser-mockup">
                    <div class="browser-header">
                        <div class="browser-dot"></div>
                        <div class="browser-dot"></div>
                        <div class="browser-dot"></div>
                    </div>
                    <div class="browser-content">
                        <div class="mock-nav">
                            <div class="mock-logo"></div>
                            <div class="mock-links">
                                <div class="mock-link"></div>
                                <div class="mock-link"></div>
                                <div class="mock-link"></div>
                            </div>
                        </div>
                        <div class="mock-hero-text">
                            <div class="mock-headline"></div>
                            <div class="mock-subtext"></div>
                            <div class="mock-cta"></div>
                        </div>
                    </div>
                </div>

                <div class="floating-testimonial">
                    <div class="testimonial-stars">★★★★★</div>
                    <p class="testimonial-text">"Our bookings increased 3x within the first month of launching our new site."</p>
                    <p class="testimonial-author">Maria Santos</p>
                    <p class="testimonial-role">Owner, Santos Hair Studio</p>
                </div>
            </div>
        </div>
    </section>

    '''

    if re.search(pattern, content, re.DOTALL):
        content = re.sub(pattern, correct_structure, content, flags=re.DOTALL)
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Fixed: {filepath}")
    else:
        print("Pattern not found in main page")


if __name__ == "__main__":
    fix_main_page()
