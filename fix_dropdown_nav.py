#!/usr/bin/env python3
"""
Fix Service Industries dropdown navigation in all landing pages
"""

import os

# Define industries with their paths and display names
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

def generate_dropdown_html(current_industry=None):
    """Generate the dropdown HTML"""
    links = []
    for path, name in INDUSTRIES:
        href = f"/{path}/"
        active_style = ' style="color: var(--accent, #c17f59);"' if path == current_industry else ''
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


def fix_industry_page(industry_path):
    """Fix dropdown in an industry-specific page"""
    filepath = f"/Users/blackhat01/web-design-landing/{industry_path}/index.html"

    if not os.path.exists(filepath):
        print(f"Skipping (not found): {filepath}")
        return

    with open(filepath, 'r') as f:
        content = f.read()

    # Check if dropdown HTML is already in nav
    if 'nav-dropdown-trigger' in content and '</nav>' in content:
        # Check if it's in the nav section by looking for it before </nav>
        nav_end = content.find('</nav>')
        dropdown_in_nav = 'nav-dropdown-trigger' in content[:nav_end]

        if dropdown_in_nav:
            print(f"Already fixed: {filepath}")
            return

    # Generate dropdown with current industry highlighted
    dropdown_html = generate_dropdown_html(current_industry=industry_path)

    # Find and replace the nav section - look for the specific pattern
    old_nav = '''    <nav>
        <div class="container">
            <a href="/" class="logo">
                <img src="/assets/logo.png" alt="Advanced Marketing">
            </a>
            <a href="#contact" class="nav-cta">Get Started</a>
        </div>
    </nav>'''

    new_nav = f'''    <nav>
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
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Fixed: {filepath}")
    else:
        print(f"Nav pattern not found: {filepath}")


def fix_main_page():
    """Fix dropdown in main index.html"""
    filepath = "/Users/blackhat01/web-design-landing/index.html"

    with open(filepath, 'r') as f:
        content = f.read()

    # Generate dropdown
    dropdown_html = generate_dropdown_html()

    # Check if dropdown already in nav-links
    if '<div class="nav-dropdown">' in content:
        nav_links_start = content.find('<div class="nav-links">')
        nav_links_end = content.find('</div>', nav_links_start)
        if 'nav-dropdown' in content[nav_links_start:nav_links_end + 100]:
            print(f"Already fixed: {filepath}")
            return

    # Find and update nav-links section
    old_pattern = '''            <div class="nav-links">
                <a href="#examples">Examples</a>'''

    new_pattern = f'''            <div class="nav-links">
                {dropdown_html}
                <a href="#examples">Examples</a>'''

    if old_pattern in content:
        content = content.replace(old_pattern, new_pattern)
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Fixed: {filepath}")
    else:
        print(f"Nav pattern not found: {filepath}")


def main():
    print("Fixing Service Industries dropdown in all pages...\n")

    # Fix main page
    fix_main_page()

    # Fix all industry pages
    for industry_path, industry_name in INDUSTRIES:
        fix_industry_page(industry_path)

    print("\nDone!")


if __name__ == "__main__":
    main()
