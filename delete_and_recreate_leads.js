const https = require('https');
const fs = require('fs');

// Configuration
const ACCESS_TOKEN = 'EAAKJuvYZBJbgBQpCZAdughfZC4VrLQaozR8eJIQ0EW6TJ4gyXgUDeGrbzPET8mhFalgA8SuYSxdvYj9wFMY7QZBinRJbY11U1GMX06ZBsK1pz8YVAzjFd3eAtZCHmmLdZClMgZA0cZBnlRZAW7LYItiRyCuZCdJXnS2fEeEpGWBYtGZCPschTcBKAwNqe6zJsnnK79SZAyjZBt8PlVFEYO65ZBMxZAmAPDBj3TSq1ETYykc8pSGZBmjjfkrA2rWKWJ5uNXOfOOp7RXY4FMiuUNAAKwcq6niOPXAbHm9L4taxXmWKMnA9cMZCbm498RkO4zv2z6tnHQ0oMZD';
const AD_ACCOUNT_ID = 'act_2270551216699904';
const PAGE_ID = '936545672876282';

// Campaign IDs to delete (from previous creation)
const campaignIdsToDelete = [
  '120238804640270430', '120238804644030430', '120238804647590430',
  '120238804649480430', '120238804650010430', '120238804650730430',
  '120238804651350430', '120238804652320430', '120238804652570430',
  '120238804653430430', '120238804654530430', '120238804655250430',
  '120238804655700430', '120238804656690430', '120238804657160430'
];

// Industries with their targeting
const industries = [
  { name: 'Accountant', slug: 'accountant', age_min: 28, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Tired of chasing clients? Get a professional accounting website that brings clients to you. Fill out this quick form for a FREE custom mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom website mockup within 24 hours.',
    questions: ['Business Name', 'Current Website (if any)', 'How many new clients do you want per month?'] },
  { name: 'Aesthetician', slug: 'aesthetician', age_min: 25, age_max: 55,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Your beauty business deserves a stunning online presence. Get a FREE custom website mockup that showcases your work beautifully.',
    thankYouMessage: 'Thanks! We\'ll create your custom beauty website mockup within 24 hours.',
    questions: ['Business Name', 'Services You Offer', 'Current Website (if any)'] },
  { name: 'Auto Repair', slug: 'auto-repair', age_min: 30, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Stop losing customers to shops with better websites. Get a FREE professional auto repair website mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom auto shop website mockup within 24 hours.',
    questions: ['Shop Name', 'Services You Offer', 'Current Website (if any)'] },
  { name: 'Chiropractor', slug: 'chiropractor', age_min: 28, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Attract more patients with a website built for chiropractors. Get a FREE custom mockup today.',
    thankYouMessage: 'Thanks! We\'ll create your custom chiropractic website mockup within 24 hours.',
    questions: ['Practice Name', 'Specialties', 'Current Website (if any)'] },
  { name: 'Dentist', slug: 'dentist', age_min: 28, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'New patients are searching online. Make sure they find YOU with a professional dental website. Get a FREE mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom dental website mockup within 24 hours.',
    questions: ['Practice Name', 'Services Offered', 'Current Website (if any)'] },
  { name: 'Doctor', slug: 'doctor', age_min: 30, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Your medical practice needs a website that reflects your expertise. Get a FREE custom website mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom medical practice website mockup within 24 hours.',
    questions: ['Practice Name', 'Specialty', 'Current Website (if any)'] },
  { name: 'Financial Advisor', slug: 'financial-advisor', age_min: 30, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Build credibility and attract affluent clients. Get a FREE professional financial advisor website mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom financial advisor website mockup within 24 hours.',
    questions: ['Company Name', 'Services You Offer', 'Current Website (if any)'] },
  { name: 'HVAC', slug: 'hvac', age_min: 28, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'When homeowners need HVAC service, they search online first. Be the company they find. Get a FREE website mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom HVAC website mockup within 24 hours.',
    questions: ['Company Name', 'Services You Offer', 'Current Website (if any)'] },
  { name: 'Lawyer', slug: 'lawyer', age_min: 30, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Potential clients research lawyers online. Stand out with a professional website. Get a FREE custom mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom law firm website mockup within 24 hours.',
    questions: ['Firm Name', 'Practice Areas', 'Current Website (if any)'] },
  { name: 'Personal Trainer', slug: 'personal-trainer', age_min: 24, age_max: 50,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Attract premium clients with a personal trainer website that showcases your results. Get a FREE mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom fitness website mockup within 24 hours.',
    questions: ['Business Name', 'Training Specialties', 'Current Website (if any)'] },
  { name: 'Plumber', slug: 'plumber', age_min: 28, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Homeowners need to trust their plumber. Build that trust with a professional website. Get a FREE mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom plumbing website mockup within 24 hours.',
    questions: ['Company Name', 'Services You Offer', 'Current Website (if any)'] },
  { name: 'Real Estate', slug: 'real-estate', age_min: 26, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'In real estate, your online presence IS your brand. Get a FREE stunning website mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom real estate website mockup within 24 hours.',
    questions: ['Name/Brokerage', 'Areas You Serve', 'Current Website (if any)'] },
  { name: 'Restaurant', slug: 'restaurant', age_min: 28, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Hungry customers are searching for restaurants right now. Get a FREE mouth-watering website mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom restaurant website mockup within 24 hours.',
    questions: ['Restaurant Name', 'Cuisine Type', 'Current Website (if any)'] },
  { name: 'Roofer', slug: 'roofer', age_min: 28, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Homeowners research roofers before they call. Win their trust with a professional website. Get a FREE mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom roofing website mockup within 24 hours.',
    questions: ['Company Name', 'Services You Offer', 'Current Website (if any)'] },
  { name: 'Wedding Photographer', slug: 'wedding-photographer', age_min: 24, age_max: 50,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Brides are searching for their perfect photographer. Showcase your stunning work. Get a FREE website mockup.',
    thankYouMessage: 'Thanks! We\'ll create your custom photography website mockup within 24 hours.',
    questions: ['Business Name', 'Packages/Services', 'Current Website (if any)'] }
];

// API request helper
function fbApiRequest(endpoint, method, params = {}) {
  return new Promise((resolve, reject) => {
    params.access_token = ACCESS_TOKEN;

    let postData = '';
    let url = endpoint;

    if (method === 'GET' || method === 'DELETE') {
      const queryString = new URLSearchParams(params).toString();
      url = `${endpoint}?${queryString}`;
    } else {
      postData = new URLSearchParams(params).toString();
    }

    const options = {
      hostname: 'graph.facebook.com',
      path: `/v21.0/${url}`,
      method: method,
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
    };

    if (postData) {
      options.headers['Content-Length'] = Buffer.byteLength(postData);
    }

    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(data));
        } catch (e) {
          resolve({ raw: data });
        }
      });
    });
    req.on('error', reject);
    if (postData) req.write(postData);
    req.end();
  });
}

// Delete a campaign
async function deleteCampaign(campaignId) {
  return fbApiRequest(campaignId, 'DELETE');
}

// Check if lead forms exist
async function getExistingLeadForms() {
  const result = await fbApiRequest(`${PAGE_ID}/leadgen_forms`, 'GET', { limit: 100 });
  return result.data || [];
}

// Create a lead form
async function createLeadForm(industry) {
  const params = {
    name: `${industry.name} - Website Lead Form`,
    questions: JSON.stringify([
      { type: 'FULL_NAME', key: 'full_name' },
      { type: 'EMAIL', key: 'email' },
      { type: 'PHONE', key: 'phone_number' },
      { type: 'CUSTOM', key: 'business_name', label: industry.questions[0] }
    ]),
    privacy_policy: JSON.stringify({ url: 'https://advancedmarketing.co/privacy' }),
    follow_up_action_url: `https://website.advancedmarketing.co/${industry.slug}/`,
    thank_you_page: JSON.stringify({
      title: 'Thank You!',
      body: industry.thankYouMessage,
      button_text: 'Visit Website',
      button_type: 'VIEW_WEBSITE',
      website_url: `https://website.advancedmarketing.co/${industry.slug}/`
    }),
    context_card: JSON.stringify({
      title: 'Get Your Free Website Mockup',
      style: 'PARAGRAPH_STYLE',
      content: ['Professional design tailored to your business', 'No obligation - completely free', 'Delivered within 24 hours']
    })
  };

  return fbApiRequest(`${PAGE_ID}/leadgen_forms`, 'POST', params);
}

// Create campaign with LEAD_GENERATION objective
async function createLeadCampaign(industry) {
  const params = {
    name: `${industry.name} - Lead Gen`,
    objective: 'OUTCOME_LEADS',
    status: 'PAUSED',
    special_ad_categories: '[]'
  };
  return fbApiRequest(`${AD_ACCOUNT_ID}/campaigns`, 'POST', params);
}

// Create ad set for leads
async function createLeadAdSet(industry, campaignId) {
  const params = {
    name: `${industry.name} - Lead Ad Set`,
    campaign_id: campaignId,
    daily_budget: '500', // $5.00 in cents
    billing_event: 'IMPRESSIONS',
    optimization_goal: 'LEAD_GENERATION',
    bid_strategy: 'LOWEST_COST_WITHOUT_CAP',
    targeting: JSON.stringify({
      geo_locations: { countries: ['US'] },
      age_min: industry.age_min,
      age_max: industry.age_max,
      publisher_platforms: ['facebook', 'instagram'],
      facebook_positions: ['feed', 'instant_article', 'instream_video', 'marketplace'],
      instagram_positions: ['stream', 'story', 'explore', 'reels']
    }),
    status: 'PAUSED',
    promoted_object: JSON.stringify({ page_id: PAGE_ID })
  };
  return fbApiRequest(`${AD_ACCOUNT_ID}/adsets`, 'POST', params);
}

// Main execution
async function main() {
  console.log('=== STEP 1: Deleting existing campaigns ===\n');

  for (const campaignId of campaignIdsToDelete) {
    console.log(`Deleting campaign ${campaignId}...`);
    const result = await deleteCampaign(campaignId);
    if (result.success) {
      console.log(`   Deleted successfully`);
    } else if (result.error) {
      console.log(`   Error: ${result.error.message}`);
    }
    await new Promise(r => setTimeout(r, 300));
  }

  console.log('\n=== STEP 2: Checking existing lead forms ===\n');

  const existingForms = await getExistingLeadForms();
  console.log(`Found ${existingForms.length} existing lead forms`);
  existingForms.forEach(f => console.log(`   - ${f.name} (${f.id})`));

  console.log('\n=== STEP 3: Creating lead forms if needed ===\n');

  const formMap = {};
  for (const industry of industries) {
    // Check if form already exists
    const existingForm = existingForms.find(f => f.name && f.name.includes(industry.name));

    if (existingForm) {
      console.log(`${industry.name}: Using existing form ${existingForm.id}`);
      formMap[industry.name] = existingForm.id;
    } else {
      console.log(`${industry.name}: Creating new lead form...`);
      const result = await createLeadForm(industry);
      if (result.id) {
        console.log(`   Created form: ${result.id}`);
        formMap[industry.name] = result.id;
      } else {
        console.log(`   Error: ${result.error?.message || JSON.stringify(result)}`);
      }
      await new Promise(r => setTimeout(r, 500));
    }
  }

  console.log('\n=== STEP 4: Creating lead gen campaigns ===\n');

  const results = [];

  for (const industry of industries) {
    console.log(`\n${industry.name}:`);

    // Create campaign
    console.log('   Creating campaign...');
    const campaign = await createLeadCampaign(industry);
    if (campaign.error) {
      console.log(`   Campaign Error: ${campaign.error.message}`);
      results.push({ name: industry.name, error: campaign.error.message });
      continue;
    }
    console.log(`   Campaign ID: ${campaign.id}`);

    // Create ad set
    console.log('   Creating ad set...');
    const adSet = await createLeadAdSet(industry, campaign.id);
    if (adSet.error) {
      console.log(`   Ad Set Error: ${adSet.error.message}`);
      results.push({
        name: industry.name,
        campaignId: campaign.id,
        formId: formMap[industry.name],
        error: adSet.error.message
      });
      continue;
    }
    console.log(`   Ad Set ID: ${adSet.id}`);

    results.push({
      name: industry.name,
      slug: industry.slug,
      campaignId: campaign.id,
      adSetId: adSet.id,
      formId: formMap[industry.name],
      headline: industry.headline,
      primaryText: industry.primaryText,
      age_min: industry.age_min,
      age_max: industry.age_max,
      success: true
    });

    console.log(`   Complete!`);
    await new Promise(r => setTimeout(r, 500));
  }

  // Summary
  console.log('\n\n========== SUMMARY ==========\n');
  const successful = results.filter(r => r.success);
  const failed = results.filter(r => r.error);

  console.log(`Successful: ${successful.length}/15`);
  successful.forEach(r => console.log(`   - ${r.name}: Campaign ${r.campaignId}, AdSet ${r.adSetId}`));

  if (failed.length > 0) {
    console.log(`\nFailed: ${failed.length}/15`);
    failed.forEach(r => console.log(`   - ${r.name}: ${r.error}`));
  }

  // Save results
  fs.writeFileSync('lead_campaigns.json', JSON.stringify(results, null, 2));
  console.log('\nResults saved to lead_campaigns.json');

  console.log('\nNote: Ad creatives and ads cannot be created until the Facebook app is in Live mode.');
  console.log('Once verified, run the finish_lead_ads.js script to complete setup.');
}

main().catch(console.error);
