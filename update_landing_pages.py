#!/usr/bin/env python3
"""Add embedded contact forms with industry tracking to all landing pages"""

import os
import re

# Industry mappings
industries = {
    'roofer': 'Roofer',
    'lawyer': 'Lawyer',
    'doctor': 'Doctor',
    'aesthetician': 'Aesthetician',
    'accountant': 'Accountant',
    'dentist': 'Dentist',
    'real-estate': 'Real Estate Agent',
    'plumber': 'Plumber',
    'hvac': 'HVAC',
    'personal-trainer': 'Personal Trainer',
    'restaurant': 'Restaurant',
    'wedding-photographer': 'Wedding Photographer',
    'auto-repair': 'Auto Repair',
    'chiropractor': 'Chiropractor',
    'financial-advisor': 'Financial Advisor'
}

# Form CSS to add
form_css = '''
        /* Contact Form Styles */
        .contact-section {
            padding: 100px 0;
            background: var(--bg, #0a0a0a);
        }

        .contact-form-container {
            max-width: 600px;
            margin: 0 auto;
            background: var(--bg-card, #141414);
            border: 1px solid var(--border, rgba(255,255,255,0.1));
            border-radius: 16px;
            padding: 48px;
        }

        .contact-form-header {
            text-align: center;
            margin-bottom: 32px;
        }

        .contact-form-header h2 {
            font-size: 28px;
            margin-bottom: 8px;
        }

        .contact-form-header p {
            color: var(--text-muted, #888);
        }

        .contact-form {
            display: flex;
            flex-direction: column;
            gap: 20px;
        }

        .form-row {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }

        .form-group {
            display: flex;
            flex-direction: column;
            gap: 8px;
        }

        .form-group label {
            font-size: 14px;
            font-weight: 500;
        }

        .form-group label .required {
            color: var(--accent, #ff6b35);
        }

        .form-group input,
        .form-group select,
        .form-group textarea {
            background: var(--bg, #0a0a0a);
            border: 1px solid var(--border, rgba(255,255,255,0.1));
            border-radius: 8px;
            padding: 14px 16px;
            font-size: 15px;
            color: var(--text, #fff);
            transition: border-color 0.3s;
        }

        .form-group input:focus,
        .form-group select:focus,
        .form-group textarea:focus {
            outline: none;
            border-color: var(--accent, #ff6b35);
        }

        .form-group input::placeholder,
        .form-group textarea::placeholder {
            color: var(--text-muted, #888);
        }

        .form-group textarea {
            min-height: 120px;
            resize: vertical;
        }

        .form-submit {
            background: var(--accent, #ff6b35);
            color: white;
            border: none;
            padding: 16px 32px;
            font-size: 16px;
            font-weight: 600;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s;
        }

        .form-submit:hover {
            opacity: 0.9;
            transform: translateY(-2px);
        }

        .form-submit:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }

        .form-note {
            text-align: center;
            font-size: 13px;
            color: var(--text-muted, #888);
            margin-top: 8px;
        }

        .success-message {
            display: none;
            text-align: center;
            padding: 40px;
        }

        .success-message.show {
            display: block;
        }

        .success-icon {
            width: 64px;
            height: 64px;
            background: var(--accent, #ff6b35);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 32px;
            margin: 0 auto 20px;
        }

        @media (max-width: 768px) {
            .form-row {
                grid-template-columns: 1fr;
            }
            .contact-form-container {
                padding: 32px 24px;
            }
        }
'''

# Form HTML to add
def get_form_html(industry):
    return f'''
    <!-- Contact Form Section -->
    <section class="contact-section" id="contact">
        <div class="container">
            <div class="contact-form-container">
                <div class="contact-form-header">
                    <h2>Get Your Free Quote</h2>
                    <p>Fill out the form below and we'll get back to you within 24 hours.</p>
                </div>

                <form class="contact-form" id="contactForm">
                    <input type="hidden" name="industry" value="{industry}">

                    <div class="form-row">
                        <div class="form-group">
                            <label>Full Name <span class="required">*</span></label>
                            <input type="text" name="name" placeholder="John Smith" required>
                        </div>
                        <div class="form-group">
                            <label>Business Name</label>
                            <input type="text" name="company" placeholder="Your Business">
                        </div>
                    </div>

                    <div class="form-row">
                        <div class="form-group">
                            <label>Email Address <span class="required">*</span></label>
                            <input type="email" name="email" placeholder="john@business.com" required>
                        </div>
                        <div class="form-group">
                            <label>Phone Number <span class="required">*</span></label>
                            <input type="tel" name="phone" placeholder="(555) 123-4567" required>
                        </div>
                    </div>

                    <div class="form-group">
                        <label>Budget Range</label>
                        <select name="budget">
                            <option value="">Select your budget</option>
                            <option value="1000-2500">$1,000 - $2,500 (Starter)</option>
                            <option value="2500-5000">$2,500 - $5,000 (Professional)</option>
                            <option value="5000+">$5,000+ (Enterprise)</option>
                            <option value="not-sure">Not sure yet</option>
                        </select>
                    </div>

                    <div class="form-group">
                        <label>Tell us about your project <span class="required">*</span></label>
                        <textarea name="project" placeholder="What do you want your new website to accomplish?" required></textarea>
                    </div>

                    <button type="submit" class="form-submit">Get My Free Quote</button>
                    <p class="form-note">No payment required. We'll contact you to discuss your project.</p>
                </form>

                <div class="success-message" id="successMessage">
                    <div class="success-icon">✓</div>
                    <h3>Thank You!</h3>
                    <p>Your inquiry has been received. We'll reach out within 24 hours to discuss your project.</p>
                </div>
            </div>
        </div>
    </section>
'''

# Form JavaScript
form_js = '''
    <script>
        const form = document.getElementById('contactForm');
        const successMessage = document.getElementById('successMessage');

        form.addEventListener('submit', async function(e) {
            e.preventDefault();

            const submitBtn = form.querySelector('.form-submit');
            const originalText = submitBtn.textContent;
            submitBtn.textContent = 'Sending...';
            submitBtn.disabled = true;

            const formData = new FormData(form);
            const data = Object.fromEntries(formData.entries());

            try {
                const response = await fetch('/.netlify/functions/submit-lead', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(data)
                });

                const result = await response.json();

                if (response.ok && result.success) {
                    if (result.payment_required && result.payment_url) {
                        submitBtn.textContent = 'Redirecting to payment...';
                        window.location.href = result.payment_url;
                        return;
                    }
                    form.style.display = 'none';
                    successMessage.classList.add('show');
                } else {
                    alert(result.error || 'There was an error. Please try again.');
                    submitBtn.textContent = originalText;
                    submitBtn.disabled = false;
                }
            } catch (error) {
                alert('There was an error. Please try again.');
                submitBtn.textContent = originalText;
                submitBtn.disabled = false;
            }
        });
    </script>
'''

def update_landing_page(folder, industry):
    filepath = f'/Users/blackhat01/web-design-landing/{folder}/index.html'

    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return False

    with open(filepath, 'r') as f:
        content = f.read()

    # Check if form already exists
    if 'id="contactForm"' in content:
        print(f"Form already exists in {folder}")
        return True

    # Add CSS before </style>
    content = content.replace('</style>', form_css + '\n    </style>')

    # Replace /#contact links with #contact
    content = content.replace('href="/#contact"', 'href="#contact"')

    # Add form section before footer
    content = content.replace('<footer>', get_form_html(industry) + '\n    <footer>')

    # Add JavaScript before </body>
    content = content.replace('</body>', form_js + '\n</body>')

    with open(filepath, 'w') as f:
        f.write(content)

    print(f"Updated {folder} with industry: {industry}")
    return True

# Update all landing pages
for folder, industry in industries.items():
    update_landing_page(folder, industry)

print("\nAll landing pages updated with embedded forms!")
