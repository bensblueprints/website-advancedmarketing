#!/usr/bin/env python3
"""
Final fix - uses regex to handle all nav/header variations
"""

import os
import re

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
        }

        .nav-dropdown-menu a:hover .industry-dot {
            opacity: 1;
        }

        @media (max-width: 768px) {
            .nav-dropdown { display: none; }
        }
"""

def generate_dropdown_html(current_industry=None):
    links = []
    for path, name in INDUSTRIES:
        href = f"/{path}/"
        style = ' style="color: var(--accent, #c17f59) !important;"' if path == current_industry else ''
        links.append(f'                            <a href="{href}"{style}><span class="industry-dot"></span>{name}</a>')

    return f'''<div class="nav-dropdown">
                    <button class="nav-dropdown-trigger">
                        Service Industries
                        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
                    </button>
                    <div class="nav-dropdown-menu">
{chr(10).join(links)}
                    </div>
                </div>'''


def fix_page(filepath, current_industry=None):
    if not os.path.exists(filepath):
        print(f"Not found: {filepath}")
        return

    with open(filepath, 'r') as f:
        content = f.read()

    # Skip if already has dropdown in navigation area
    if '<div class="nav-dropdown">' in content:
        # Check it's before the hero section
        hero_idx = content.find('class="hero"')
        dropdown_idx = content.find('<div class="nav-dropdown">')
        if hero_idx > 0 and dropdown_idx > 0 and dropdown_idx < hero_idx:
            print(f"Already done: {filepath}")
            return

    # Add CSS if needed
    if '.nav-dropdown {' not in content:
        content = content.replace('</style>', DROPDOWN_CSS + '\n    </style>', 1)

    dropdown = generate_dropdown_html(current_industry)

    # Pattern 1: <nav> with class="nav-cta"
    # Matches: <a href="...">...</a> followed by <a ... class="nav-cta">
    nav_pattern = re.compile(
        r'(<a[^>]*class="logo"[^>]*>.*?</a>)\s*\n(\s*)(<a[^>]*class="nav-cta")',
        re.DOTALL
    )

    if nav_pattern.search(content):
        content = nav_pattern.sub(rf'\1\n\2{dropdown}\n\2\3', content)
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Fixed (nav-cta pattern): {filepath}")
        return

    # Pattern 2: <header> with class="header-cta"
    header_pattern = re.compile(
        r'(<img[^>]*class="logo"[^>]*>)\s*\n(\s*)</a>\s*\n(\s*)(<a[^>]*class="header-cta")',
        re.DOTALL
    )

    if header_pattern.search(content):
        content = header_pattern.sub(rf'\1\n\2</a>\n\3{dropdown}\n\3\4', content)
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Fixed (header-cta pattern): {filepath}")
        return

    # Pattern 3: nav-links pattern (main page)
    navlinks_pattern = re.compile(
        r'(<div class="nav-links">)\s*\n(\s*)(<a href="#)',
        re.DOTALL
    )

    if navlinks_pattern.search(content):
        content = navlinks_pattern.sub(rf'\1\n\2{dropdown}\n\2\3', content)
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Fixed (nav-links pattern): {filepath}")
        return

    print(f"No pattern matched: {filepath}")


def main():
    print("Final navigation fix...\n")

    # Main page
    fix_page("/Users/blackhat01/web-design-landing/index.html")

    # Industry pages
    for path, name in INDUSTRIES:
        fix_page(f"/Users/blackhat01/web-design-landing/{path}/index.html", path)

    print("\nComplete!")


if __name__ == "__main__":
    main()
