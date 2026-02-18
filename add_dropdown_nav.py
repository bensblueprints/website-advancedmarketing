#!/usr/bin/env python3
"""
Add Service Industries dropdown navigation to all landing pages
"""

import os
import re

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

# CSS for dropdown navigation
DROPDOWN_CSS = """
        /* Service Industries Dropdown */
        .nav-dropdown {
            position: relative;
        }

        .nav-dropdown-trigger {
            display: flex;
            align-items: center;
            gap: 0.4rem;
            color: var(--text-secondary, #a8a5a0);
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
            color: var(--text-primary, #f7f5f2);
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
            color: rgba(255,255,255,0.7);
            text-decoration: none;
            font-size: 0.85rem;
            font-weight: 500;
            transition: all 0.2s ease;
        }

        .nav-dropdown-menu a:hover {
            background: rgba(255,255,255,0.05);
            color: #fff;
            padding-left: 1.5rem;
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

        /* Mobile dropdown */
        @media (max-width: 768px) {
            .nav-dropdown {
                display: none;
            }
        }
"""

def generate_dropdown_html(current_industry=None, is_root=False):
    """Generate the dropdown HTML, highlighting the current industry"""
    base_path = "/" if is_root else "/"

    links = []
    for path, name in INDUSTRIES:
        href = f"{base_path}{path}/" if not is_root else f"/{path}/"
        active_class = ' style="color: var(--accent, #c17f59);"' if path == current_industry else ''
        links.append(f'                            <a href="{href}"{active_class}><span class="industry-dot"></span>{name}</a>')

    dropdown_html = f'''                <div class="nav-dropdown">
                    <button class="nav-dropdown-trigger">
                        Service Industries
                        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
                    </button>
                    <div class="nav-dropdown-menu">
{chr(10).join(links)}
                    </div>
                </div>'''
    return dropdown_html


def add_dropdown_to_main_page():
    """Add dropdown to main index.html"""
    filepath = "/Users/blackhat01/web-design-landing/index.html"

    with open(filepath, 'r') as f:
        content = f.read()

    # Add CSS before </style>
    if '.nav-dropdown' not in content:
        content = content.replace('    </style>', DROPDOWN_CSS + '\n    </style>')

    # Add dropdown to nav-links (after logo, before other links)
    dropdown_html = generate_dropdown_html(is_root=True)

    # Find the nav-links div and add dropdown at the beginning
    nav_links_pattern = r'(<div class="nav-links">)\s*\n\s*(<a href="#examples">)'
    replacement = r'\1\n' + dropdown_html + r'\n                \2'

    if 'nav-dropdown' not in content:
        content = re.sub(nav_links_pattern, replacement, content)

    with open(filepath, 'w') as f:
        f.write(content)

    print(f"Updated: {filepath}")


def add_dropdown_to_industry_page(industry_path):
    """Add dropdown to an industry-specific page"""
    filepath = f"/Users/blackhat01/web-design-landing/{industry_path}/index.html"

    if not os.path.exists(filepath):
        print(f"Skipping (not found): {filepath}")
        return

    with open(filepath, 'r') as f:
        content = f.read()

    # Add CSS before </style>
    if '.nav-dropdown' not in content:
        content = content.replace('    </style>', DROPDOWN_CSS + '\n    </style>')

    # Generate dropdown with current industry highlighted
    dropdown_html = generate_dropdown_html(current_industry=industry_path, is_root=False)

    # Different patterns for different page structures
    # Pattern 1: nav with just logo and CTA
    pattern1 = r'(<nav[^>]*>)\s*\n\s*(<div class="container">)\s*\n\s*(<a[^>]*class="logo"[^>]*>.*?</a>)\s*\n\s*(<a[^>]*class="nav-cta"[^>]*>)'

    if 'nav-dropdown' not in content:
        # Check if this nav structure exists
        if re.search(pattern1, content, re.DOTALL):
            # Insert dropdown between logo and CTA
            def replacer(m):
                return f'''{m.group(1)}
        {m.group(2)}
            {m.group(3)}
{dropdown_html}
            {m.group(4)}'''
            content = re.sub(pattern1, replacer, content, flags=re.DOTALL)
        else:
            # Try simpler pattern - just add after </a> logo
            pattern2 = r'(<a[^>]*class="logo"[^>]*>\s*<img[^>]*>\s*</a>)\s*\n(\s*)(<a[^>]*class="nav-cta")'
            if re.search(pattern2, content):
                def replacer2(m):
                    return f'''{m.group(1)}
{dropdown_html}
{m.group(2)}{m.group(3)}'''
                content = re.sub(pattern2, replacer2, content)

    with open(filepath, 'w') as f:
        f.write(content)

    print(f"Updated: {filepath}")


def main():
    print("Adding Service Industries dropdown to all pages...\n")

    # Update main page
    add_dropdown_to_main_page()

    # Update all industry pages
    for industry_path, industry_name in INDUSTRIES:
        add_dropdown_to_industry_page(industry_path)

    print("\nDone! All pages updated with Service Industries dropdown.")


if __name__ == "__main__":
    main()
