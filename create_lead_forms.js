const https = require('https');

// Configuration
const PAGE_ID = '936545672876282'; // Advanced Marketing Community
const PAGE_ACCESS_TOKEN = 'EAAKJuvYZBJbgBQtY59auKkBZBGR93hZA4VdSr8enUl84o2ZBZAC2axw5wu7woYRH7GF19jzQb2wEjkpHkh9YbLxDbcQsmYcPqke4za1J23OCas8h1nZApiQN1DybaGHvfQZCeWR3RRvEGCrzRjtIp4swZBuJEGEecY2r1ZA5a7V88ZCoMMzkZBjdwueJorUXHGZBGOkptZB6dAT0gsZCLOiZAkukvsxJGzRPUiS1AuZAh55XzEkZD';
const AD_ACCOUNT_ID = 'act_2270551216699904'; // Just Featured
const BASE_URL = 'https://website.advancedmarketing.co';
const PRIVACY_POLICY_URL = 'https://advancedmarketing.co/privacy-policy';

// Service industries with display names
const industries = [
  { slug: 'accountant', name: 'Accountant', headline: 'Get Expert Accounting Services' },
  { slug: 'aesthetician', name: 'Aesthetician', headline: 'Transform Your Beauty Business' },
  { slug: 'auto-repair', name: 'Auto Repair', headline: 'Grow Your Auto Repair Shop' },
  { slug: 'chiropractor', name: 'Chiropractor', headline: 'Expand Your Chiropractic Practice' },
  { slug: 'dentist', name: 'Dentist', headline: 'Grow Your Dental Practice' },
  { slug: 'doctor', name: 'Doctor', headline: 'Expand Your Medical Practice' },
  { slug: 'financial-advisor', name: 'Financial Advisor', headline: 'Scale Your Financial Advisory' },
  { slug: 'hvac', name: 'HVAC', headline: 'Grow Your HVAC Business' },
  { slug: 'lawyer', name: 'Lawyer', headline: 'Expand Your Law Practice' },
  { slug: 'personal-trainer', name: 'Personal Trainer', headline: 'Scale Your Fitness Business' },
  { slug: 'plumber', name: 'Plumber', headline: 'Grow Your Plumbing Business' },
  { slug: 'real-estate', name: 'Real Estate', headline: 'Dominate Your Real Estate Market' },
  { slug: 'restaurant', name: 'Restaurant', headline: 'Fill Your Restaurant Tables' },
  { slug: 'roofer', name: 'Roofer', headline: 'Grow Your Roofing Business' },
  { slug: 'wedding-photographer', name: 'Wedding Photographer', headline: 'Book More Wedding Clients' }
];

// Create a lead form for an industry
async function createLeadForm(industry) {
  const formData = {
    name: `${industry.name} - Website Lead Form`,
    questions: JSON.stringify([
      { type: 'FULL_NAME', key: 'full_name' },
      { type: 'EMAIL', key: 'email' },
      { type: 'PHONE', key: 'phone_number' },
      { type: 'COMPANY_NAME', key: 'company_name' },
      {
        type: 'CUSTOM',
        key: 'business_goal',
        label: 'What is your biggest business challenge?',
        options: [
          { value: 'more_leads', key: 'More leads/customers' },
          { value: 'better_website', key: 'Better website' },
          { value: 'social_media', key: 'Social media presence' },
          { value: 'other', key: 'Other' }
        ]
      }
    ]),
    privacy_policy: JSON.stringify({
      url: PRIVACY_POLICY_URL,
      link_text: 'Privacy Policy'
    }),
    context_card: JSON.stringify({
      title: industry.headline,
      style: 'PARAGRAPH_STYLE',
      content: [`Get a free consultation for your ${industry.name.toLowerCase()} business. We help local businesses grow with proven marketing strategies and will be in touch within 24 hours.`],
      button_text: 'Get Started'
    }),
    thank_you_page: JSON.stringify({
      title: 'Thank You!',
      body: `We've received your information and will contact you soon about growing your ${industry.name.toLowerCase()} business.`,
      button_text: 'Visit Our Website',
      button_type: 'VIEW_WEBSITE',
      website_url: `${BASE_URL}/${industry.slug}/`
    }),
    follow_up_action_url: `${BASE_URL}/${industry.slug}/`,
    locale: 'en_US',
    access_token: PAGE_ACCESS_TOKEN
  };

  return new Promise((resolve, reject) => {
    const postData = new URLSearchParams(formData).toString();

    const options = {
      hostname: 'graph.facebook.com',
      port: 443,
      path: `/v24.0/${PAGE_ID}/leadgen_forms`,
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
        'Content-Length': Buffer.byteLength(postData)
      }
    };

    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', (chunk) => data += chunk);
      res.on('end', () => {
        try {
          const result = JSON.parse(data);
          if (result.error) {
            console.error(`Error creating form for ${industry.name}:`, result.error.message);
            resolve({ industry: industry.name, error: result.error.message });
          } else {
            console.log(`Created lead form for ${industry.name}: ${result.id}`);
            resolve({ industry: industry.name, formId: result.id, success: true });
          }
        } catch (e) {
          reject(e);
        }
      });
    });

    req.on('error', reject);
    req.write(postData);
    req.end();
  });
}

// Main function to create all lead forms
async function createAllLeadForms() {
  console.log('Creating lead forms for all industries...\n');

  const results = [];

  for (const industry of industries) {
    console.log(`Creating form for ${industry.name}...`);
    const result = await createLeadForm(industry);
    results.push(result);
    // Small delay to avoid rate limiting
    await new Promise(r => setTimeout(r, 1000));
  }

  console.log('\n=== SUMMARY ===');
  console.log('Successful forms:');
  results.filter(r => r.success).forEach(r => {
    console.log(`  - ${r.industry}: ${r.formId}`);
  });

  if (results.some(r => r.error)) {
    console.log('\nFailed forms:');
    results.filter(r => r.error).forEach(r => {
      console.log(`  - ${r.industry}: ${r.error}`);
    });
  }

  // Save results to file
  const fs = require('fs');
  fs.writeFileSync('lead_forms_created.json', JSON.stringify(results, null, 2));
  console.log('\nResults saved to lead_forms_created.json');

  return results;
}

createAllLeadForms().catch(console.error);
