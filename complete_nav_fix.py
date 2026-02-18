#!/usr/bin/env python3
"""
Complete fix for Service Industries dropdown navigation on all pages.
Handles both <nav> and <header> structures.
"""

import os

# Define industries
INDUSTRIES = [
    ("roofer", "Roofer"),
    ("lawyer", "Lawyer"),
    ("doctor", "Doctor"),
    ("aesthetician", "Aesthetician"),
    ("accountant", "Accountant"),
    ("dentist", "Dentist"),
    ("real-estate", "Real Estate"),
    ("plumber", "Plumber"),
    ("hvac", "HVAC"),
    ("personal-trainer", "Personal Trainer"),
    ("restaurant", "Restaurant"),
    ("wedding-photographer", "Wedding Photographer"),
    ("auto-repair", "Auto Repair"),
    ("chiropractor", "Chiropractor"),
    ("financial-advisor", "Financial Advisor"),
]

# CSS for dropdown (works with both nav themes)
DROPDOWN_CSS = """
        /* Service Industries Dropdown */
        .nav-dropdown {
            position: relative;
        }

        .nav-dropdown-trigger {
            display: flex;
            align-items: center;
            gap: 0.4rem;
            color: var(--text-muted, #a8a5a0);
            text-decoration: none;
            font-size: 0.9rem;
            font-weight: 500;
            padding: 0.5rem 0;
            cursor: pointer;
            transition: color 0.3s ease;
            background: none;
            border: none;
            font-family: inherit;
        }

        .nav-dropdown-trigger:hover {
            color: var(--text, #fff);
        }

        .nav-dropdown-trigger svg {
            width: 14px;
            height: 14px;
            transition: transform 0.3s ease;
        }

        .nav-dropdown:hover .nav-dropdown-trigger svg {
            transform: rotate(180deg);
        }

        .nav-dropdown-menu {
            position: absolute;
            top: 100%;
            left: 50%;
            transform: translateX(-50%) translateY(10px);
            min-width: 220px;
            background: rgba(20, 20, 20, 0.98);
            backdrop-filter: blur(20px);
            border: 1px solid rgba(255,255,255,0.1);
            border-radius: 12px;
            padding: 0.75rem 0;
            opacity: 0;
            visibility: hidden;
            transition: all 0.3s ease;
            z-index: 1001;
            box-shadow: 0 20px 50px rgba(0,0,0,0.4);
        }

        .nav-dropdown:hover .nav-dropdown-menu {
            opacity: 1;
            visibility: visible;
            transform: translateX(-50%) translateY(0);
        }

        .nav-dropdown-menu a {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.65rem 1.25rem;
            color: rgba(255,255,255,0.7) !important;
            text-decoration: none !important;
            font-size: 0.85rem;
            font-weight: 500;
            transition: all 0.2s ease;
            background: none !important;
            clip-path: none !important;
        }

        .nav-dropdown-menu a:hover {
            background: rgba(255,255,255,0.05) !important;
            color: #fff !important;
            padding-left: 1.5rem;
            transform: none !important;
        }

        .nav-dropdown-menu a .industry-dot {
            width: 6px;
            height: 6px;
            border-radius: 50%;
            background: var(--accent, #c17f59);
            opacity: 0.6;
            transition: opacity 0.2s;
        }

        .nav-dropdown-menu a:hover .industry-dot {
            opacity: 1;
        }

        @media (max-width: 768px) {
            .nav-dropdown {
                display: none;
            }
        }
"""

def generate_dropdown_html(current_industry=None):
    """Generate the dropdown HTML"""
    links = []
    for path, name in INDUSTRIES:
        href = f"/{path}/"
        active_style = ' style="color: var(--accent, #c17f59) !important;"' if path == current_industry else ''
        links.append(f'                            <a href="{href}"{active_style}><span class="industry-dot"></span>{name}</a>')

    return f'''<div class="nav-dropdown">
                    <button class="nav-dropdown-trigger">
                        Service Industries
                        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
                    </button>
                    <div class="nav-dropdown-menu">
{chr(10).join(links)}
                    </div>
                </div>'''


def add_css_if_needed(content):
    """Add dropdown CSS if not present"""
    if '.nav-dropdown {' not in content:
        # Find </style> and insert CSS before it
        if '</style>' in content:
            content = content.replace('</style>', DROPDOWN_CSS + '\n    </style>', 1)
    return content


def fix_nav_structure(content, current_industry=None):
    """Fix nav element structure (<nav> pattern)"""
    dropdown_html = generate_dropdown_html(current_industry)

    # Pattern for <nav> with just logo and CTA
    old_nav = '''<nav>
        <div class="container">
            <a href="/" class="logo">
                <img src="/assets/logo.png" alt="Advanced Marketing">
            </a>
            <a href="#contact" class="nav-cta">Get Started</a>
        </div>
    </nav>'''

    new_nav = f'''<nav>
        <div class="container">
            <a href="/" class="logo">
                <img src="/assets/logo.png" alt="Advanced Marketing">
            </a>
            {dropdown_html}
            <a href="#contact" class="nav-cta">Get Started</a>
        </div>
    </nav>'''

    if old_nav in content:
        content = content.replace(old_nav, new_nav)
        return content, True

    return content, False


def fix_header_structure(content, current_industry=None):
    """Fix header element structure (<header> pattern)"""
    dropdown_html = generate_dropdown_html(current_industry)

    # Pattern 1: header-content with just logo and header-cta
    old_header = '''<header>
        <div class="container">
            <div class="header-content">
                <a href="/">
                    <img src="/assets/logo.png" alt="Advanced Marketing" class="logo">
                </a>
                <a href="#contact" class="header-cta">Get Started</a>
            </div>
        </div>
    </header>'''

    new_header = f'''<header>
        <div class="container">
            <div class="header-content">
                <a href="/">
                    <img src="/assets/logo.png" alt="Advanced Marketing" class="logo">
                </a>
                {dropdown_html}
                <a href="#contact" class="header-cta">Get Started</a>
            </div>
        </div>
    </header>'''

    if old_header in content:
        content = content.replace(old_header, new_header)
        return content, True

    # Pattern 2: with indentation variations
    old_header2 = '''    <header>
        <div class="container">
            <div class="header-content">
                <a href="/">
                    <img src="/assets/logo.png" alt="Advanced Marketing" class="logo">
                </a>
                <a href="#contact" class="header-cta">Get Started</a>
            </div>
        </div>
    </header>'''

    new_header2 = f'''    <header>
        <div class="container">
            <div class="header-content">
                <a href="/">
                    <img src="/assets/logo.png" alt="Advanced Marketing" class="logo">
                </a>
                {dropdown_html}
                <a href="#contact" class="header-cta">Get Started</a>
            </div>
        </div>
    </header>'''

    if old_header2 in content:
        content = content.replace(old_header2, new_header2)
        return content, True

    return content, False


def fix_main_page():
    """Fix main index.html"""
    filepath = "/Users/blackhat01/web-design-landing/index.html"

    with open(filepath, 'r') as f:
        content = f.read()

    # Skip if already has dropdown in nav-links
    if '<div class="nav-dropdown">' in content and '<div class="nav-links">' in content:
        nav_start = content.find('<div class="nav-links">')
        nav_end = content.find('</div>', content.find('</div>', nav_start) + 1)
        if 'nav-dropdown' in content[nav_start:nav_end]:
            print(f"Already complete: {filepath}")
            return

    # Add CSS
    content = add_css_if_needed(content)

    # Fix nav-links
    dropdown_html = generate_dropdown_html()

    old_pattern = '''<div class="nav-links">
                <a href="#examples">Examples</a>'''

    new_pattern = f'''<div class="nav-links">
                {dropdown_html}
                <a href="#examples">Examples</a>'''

    if old_pattern in content and '<div class="nav-dropdown">' not in content[content.find('<div class="nav-links">'):]:
        content = content.replace(old_pattern, new_pattern)

    with open(filepath, 'w') as f:
        f.write(content)

    print(f"Fixed: {filepath}")


def fix_industry_page(industry_path, industry_name):
    """Fix an industry page"""
    filepath = f"/Users/blackhat01/web-design-landing/{industry_path}/index.html"

    if not os.path.exists(filepath):
        print(f"Not found: {filepath}")
        return

    with open(filepath, 'r') as f:
        content = f.read()

    # Check if already fixed (dropdown HTML in header/nav section)
    if '<div class="nav-dropdown">' in content:
        # Check if it's in the navigation area (before hero)
        hero_pos = content.find('class="hero"')
        dropdown_pos = content.find('<div class="nav-dropdown">')
        if hero_pos > 0 and dropdown_pos > 0 and dropdown_pos < hero_pos:
            print(f"Already complete: {filepath}")
            return

    # Add CSS
    content = add_css_if_needed(content)

    # Try nav structure first
    content, fixed = fix_nav_structure(content, industry_path)
    if fixed:
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Fixed (nav): {filepath}")
        return

    # Try header structure
    content, fixed = fix_header_structure(content, industry_path)
    if fixed:
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Fixed (header): {filepath}")
        return

    print(f"Could not fix (unknown pattern): {filepath}")


def main():
    print("Complete navigation dropdown fix...\n")

    # Fix main page
    fix_main_page()

    # Fix all industry pages
    for path, name in INDUSTRIES:
        fix_industry_page(path, name)

    print("\nDone!")


if __name__ == "__main__":
    main()
