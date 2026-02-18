#!/usr/bin/env python3
"""
Redesign dropdown menu with clean multi-column grid layout
"""

import os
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

# New improved CSS for multi-column dropdown
NEW_DROPDOWN_CSS = """
        /* Service Industries Dropdown - Clean Grid Design */
        .nav-dropdown {
            position: relative;
        }

        .nav-dropdown-trigger {
            display: flex;
            align-items: center;
            gap: 0.5rem;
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
            width: 12px;
            height: 12px;
            transition: transform 0.3s ease;
            opacity: 0.7;
        }

        .nav-dropdown:hover .nav-dropdown-trigger svg {
            transform: rotate(180deg);
        }

        .nav-dropdown-menu {
            position: absolute;
            top: calc(100% + 8px);
            left: 50%;
            transform: translateX(-50%) translateY(8px);
            width: 480px;
            background: linear-gradient(135deg, rgba(24, 24, 28, 0.98) 0%, rgba(18, 18, 22, 0.98) 100%);
            backdrop-filter: blur(24px);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 16px;
            padding: 1.25rem;
            opacity: 0;
            visibility: hidden;
            transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
            z-index: 1001;
            box-shadow: 0 25px 60px rgba(0,0,0,0.5), 0 0 0 1px rgba(255,255,255,0.05) inset;
        }

        .nav-dropdown:hover .nav-dropdown-menu {
            opacity: 1;
            visibility: visible;
            transform: translateX(-50%) translateY(0);
        }

        .nav-dropdown-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 0.25rem;
        }

        .nav-dropdown-menu a {
            display: flex;
            align-items: center;
            gap: 0.6rem;
            padding: 0.7rem 0.85rem;
            color: rgba(255,255,255,0.75) !important;
            text-decoration: none !important;
            font-size: 0.82rem;
            font-weight: 500;
            border-radius: 8px;
            transition: all 0.2s ease;
            background: transparent !important;
            clip-path: none !important;
            white-space: nowrap;
        }

        .nav-dropdown-menu a:hover {
            background: rgba(255,255,255,0.08) !important;
            color: #fff !important;
            transform: none !important;
        }

        .nav-dropdown-menu a .industry-icon {
            font-size: 1rem;
            width: 1.25rem;
            text-align: center;
            opacity: 0.8;
        }

        .nav-dropdown-menu a:hover .industry-icon {
            opacity: 1;
            transform: scale(1.1);
        }

        .nav-dropdown-menu a.active {
            background: rgba(var(--accent-rgb, 193, 127, 89), 0.15) !important;
            color: var(--accent, #c17f59) !important;
        }

        @media (max-width: 900px) {
            .nav-dropdown-menu {
                width: 360px;
            }
            .nav-dropdown-grid {
                grid-template-columns: repeat(2, 1fr);
            }
        }

        @media (max-width: 768px) {
            .nav-dropdown {
                display: none;
            }
        }
"""

def generate_new_dropdown_html(current_industry=None):
    """Generate the new grid-based dropdown HTML"""
    links = []
    for path, name, icon in INDUSTRIES:
        href = f"/{path}/"
        active_class = ' class="active"' if path == current_industry else ''
        links.append(f'<a href="{href}"{active_class}><span class="industry-icon">{icon}</span>{name}</a>')

    # Join with newlines and proper indentation
    links_html = '\n                            '.join(links)

    return f'''<div class="nav-dropdown">
                    <button class="nav-dropdown-trigger">
                        Service Industries
                        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>
                    </button>
                    <div class="nav-dropdown-menu">
                        <div class="nav-dropdown-grid">
                            {links_html}
                        </div>
                    </div>
                </div>'''


def update_page(filepath, current_industry=None):
    """Update a page with the new dropdown design"""
    if not os.path.exists(filepath):
        print(f"Not found: {filepath}")
        return

    with open(filepath, 'r') as f:
        content = f.read()

    # Remove old dropdown CSS
    old_css_pattern = r'/\* Service Industries Dropdown.*?@media \(max-width: 768px\) \{\s*\.nav-dropdown \{[^}]*\}\s*\}'
    content = re.sub(old_css_pattern, '', content, flags=re.DOTALL)

    # Add new CSS before </style>
    if '.nav-dropdown {' not in content:
        content = content.replace('</style>', NEW_DROPDOWN_CSS + '\n    </style>', 1)
    else:
        # Replace existing dropdown CSS
        content = re.sub(
            r'/\* Service Industries Dropdown[^*]*\*/.*?(?=\n\s*(/\*|</style>))',
            NEW_DROPDOWN_CSS.strip() + '\n\n        ',
            content,
            flags=re.DOTALL
        )

    # Replace old dropdown HTML with new
    new_dropdown = generate_new_dropdown_html(current_industry)

    # Pattern to match existing dropdown
    old_dropdown_pattern = r'<div class="nav-dropdown">.*?</div>\s*</div>\s*</div>'

    if re.search(old_dropdown_pattern, content, re.DOTALL):
        content = re.sub(old_dropdown_pattern, new_dropdown, content, flags=re.DOTALL)
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Updated: {filepath}")
    else:
        print(f"No dropdown found to update: {filepath}")


def main():
    print("Redesigning dropdown menus...\n")

    # Update main page
    update_page("/Users/blackhat01/web-design-landing/index.html")

    # Update all industry pages
    for path, name, icon in INDUSTRIES:
        update_page(f"/Users/blackhat01/web-design-landing/{path}/index.html", path)

    print("\nDone!")


if __name__ == "__main__":
    main()
