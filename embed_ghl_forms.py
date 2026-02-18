#!/usr/bin/env python3
"""
Embed GoHighLevel forms on all industry landing pages
"""

import os
import re

# Form ID mapping from GHL API
FORM_MAPPING = {
    "wedding-photographer": {
        "id": "WCsyOtehpfHI0sAoJpbM",
        "name": "Wedding Photographer"
    },
    "real-estate": {
        "id": "HYZNV9JFLhJhep32Is4K",
        "name": "Real Estate"
    },
    "roofer": {
        "id": "Vrzd1v4Fw2k2FcKTkA0s",
        "name": "Roofer"
    },
    "hvac": {
        "id": "fArlQhMWx94SD5CimEjU",
        "name": "HVAC"
    },
    "aesthetician": {
        "id": "TBDQ1fvqgyPoj5VDatIH",
        "name": "Aesthetician"
    },
    "personal-trainer": {
        "id": "DWqZ9Ttyqf3kLzrluZ1S",
        "name": "Personal Trainer"
    },
    "plumber": {
        "id": "UtfHuUSe828HiOpnkWS7",
        "name": "Plumber"
    },
    "restaurant": {
        "id": "loCDsLsO9wor50S6zNXd",
        "name": "Restaurant"
    },
    "dentist": {
        "id": "JolhCjPCo7Fatjnt4WR5",
        "name": "Dentist"
    },
    "lawyer": {
        "id": "7Dplmmz5CnqdSs6AVwGs",
        "name": "Lawyer"
    },
    "auto-repair": {
        "id": "HPOawQwE3V2zgGg3meQi",
        "name": "Auto Repair"
    },
    "chiropractor": {
        "id": "ha3zgnbpLn23bY7M7XN7",
        "name": "Chiropractor"
    },
    "accountant": {
        "id": "cXl4g8tZUXWTp3zW5k9Y",
        "name": "Accountant"
    },
    # Doctor already done: X0OWxRHtOQsr28V0iqXW
    # Financial Advisor - no form found in GHL
}

def generate_form_embed(form_id, form_name):
    """Generate the iframe embed code for a GHL form"""
    return f'''    <!-- Contact Form Section - GoHighLevel Embed -->
    <section class="contact-section" id="contact">
        <div class="container">
            <div class="loopflo-form-container">
                <iframe
                    src="https://api.loopflo.io/widget/form/{form_id}"
                    style="width:100%;height:956px;border:none;border-radius:12px"
                    id="inline-{form_id}"
                    data-layout="{{'id':'INLINE'}}"
                    data-trigger-type="alwaysShow"
                    data-trigger-value=""
                    data-activation-type="alwaysActivated"
                    data-activation-value=""
                    data-deactivation-type="neverDeactivate"
                    data-deactivation-value=""
                    data-form-name="{form_name}"
                    data-height="956"
                    data-layout-iframe-id="inline-{form_id}"
                    data-form-id="{form_id}"
                    title="{form_name} Lead Form"
                ></iframe>
            </div>
        </div>
    </section>
    <script src="https://api.loopflo.io/js/form_embed.js"></script>'''

LOOPFLO_CSS = """
        /* LoopFlo Form Container */
        .loopflo-form-container {
            max-width: 700px;
            margin: 0 auto;
            background: #fff;
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 20px 60px rgba(0,0,0,0.1);
        }

        .loopflo-form-container iframe {
            display: block;
            width: 100%;
            min-height: 956px;
        }

        @media (max-width: 768px) {
            .loopflo-form-container {
                border-radius: 12px;
                margin: 0 -0.5rem;
            }
            .loopflo-form-container iframe {
                min-height: 900px;
            }
        }
"""

def embed_form(filepath, industry):
    """Replace the contact form with GHL embed"""
    if industry not in FORM_MAPPING:
        print(f"No form mapping for: {industry}")
        return False

    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return False

    with open(filepath, 'r') as f:
        content = f.read()

    form_id = FORM_MAPPING[industry]["id"]
    form_name = FORM_MAPPING[industry]["name"]

    # Check if already has GHL embed
    if f'id="inline-{form_id}"' in content:
        print(f"Already embedded: {industry}")
        return True

    # Add LoopFlo CSS if not present
    if '.loopflo-form-container' not in content:
        # Add before the closing </style> or before mobile menu CSS
        if '/* LoopFlo Form Container */' not in content:
            # Find a good place to insert CSS
            if '@media (max-width: 768px) {\n            .form-row {' in content:
                content = content.replace(
                    '@media (max-width: 768px) {\n            .form-row {',
                    LOOPFLO_CSS + '\n\n        @media (max-width: 768px) {\n            .form-row {'
                )
            elif '</style>' in content:
                # Insert before first </style>
                content = content.replace('</style>', LOOPFLO_CSS + '\n    </style>', 1)

    # Generate new form embed
    new_embed = generate_form_embed(form_id, form_name)

    # Pattern to match existing contact form section
    # Try multiple patterns to catch different form structures
    patterns = [
        # Pattern 1: Standard contact form with success message
        r'<!-- Contact Form Section -->.*?<section class="contact-section".*?</section>\s*<script>\s*const form = document\.getElementById.*?</script>',
        # Pattern 2: Contact section without comment
        r'<section class="contact-section" id="contact">.*?</section>\s*<script>\s*const form = document\.getElementById.*?</script>',
        # Pattern 3: Just the contact section
        r'<section class="contact-section" id="contact">.*?</section>',
    ]

    replaced = False
    for pattern in patterns:
        if re.search(pattern, content, re.DOTALL):
            content = re.sub(pattern, new_embed, content, flags=re.DOTALL)
            replaced = True
            break

    if not replaced:
        print(f"Could not find contact form pattern in: {industry}")
        return False

    # Remove old form script if still present
    content = re.sub(
        r"<script>\s*const form = document\.getElementById\('contactForm'\).*?</script>",
        '',
        content,
        flags=re.DOTALL
    )

    with open(filepath, 'w') as f:
        f.write(content)

    print(f"Embedded form: {industry} ({form_id})")
    return True


def main():
    print("Embedding GoHighLevel forms on all industry pages...\n")

    base_dir = "/Users/blackhat01/web-design-landing"

    success = 0
    failed = 0
    skipped = 0

    for industry in FORM_MAPPING.keys():
        filepath = f"{base_dir}/{industry}/index.html"
        if embed_form(filepath, industry):
            success += 1
        else:
            failed += 1

    # Note: doctor already done, financial-advisor has no form
    print(f"\nResults: {success} embedded, {failed} failed")
    print("Note: 'doctor' already done, 'financial-advisor' has no GHL form")


if __name__ == "__main__":
    main()
