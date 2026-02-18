const https = require('https');
const fs = require('fs');

// Configuration
const ACCESS_TOKEN = 'EAAKJuvYZBJbgBQpCZAdughfZC4VrLQaozR8eJIQ0EW6TJ4gyXgUDeGrbzPET8mhFalgA8SuYSxdvYj9wFMY7QZBinRJbY11U1GMX06ZBsK1pz8YVAzjFd3eAtZCHmmLdZClMgZA0cZBnlRZAW7LYItiRyCuZCdJXnS2fEeEpGWBYtGZCPschTcBKAwNqe6zJsnnK79SZAyjZBt8PlVFEYO65ZBMxZAmAPDBj3TSq1ETYykc8pSGZBmjjfkrA2rWKWJ5uNXOfOOp7RXY4FMiuUNAAKwcq6niOPXAbHm9L4taxXmWKMnA9cMZCbm498RkO4zv2z6tnHQ0oMZD';
const AD_ACCOUNT_ID = 'act_2270551216699904';
const PAGE_ID = '936545672876282';

// Industries with their targeting
const industries = [
  { name: 'Accountant', slug: 'accountant', age_min: 28, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Tired of chasing clients? Get a professional accounting website that brings clients to you. Fill out this quick form for a FREE custom mockup.' },
  { name: 'Aesthetician', slug: 'aesthetician', age_min: 25, age_max: 55,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Your beauty business deserves a stunning online presence. Get a FREE custom website mockup that showcases your work beautifully.' },
  { name: 'Auto Repair', slug: 'auto-repair', age_min: 30, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Stop losing customers to shops with better websites. Get a FREE professional auto repair website mockup.' },
  { name: 'Chiropractor', slug: 'chiropractor', age_min: 28, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Attract more patients with a website built for chiropractors. Get a FREE custom mockup today.' },
  { name: 'Dentist', slug: 'dentist', age_min: 28, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'New patients are searching online. Make sure they find YOU with a professional dental website. Get a FREE mockup.' },
  { name: 'Doctor', slug: 'doctor', age_min: 30, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Your medical practice needs a website that reflects your expertise. Get a FREE custom website mockup.' },
  { name: 'Financial Advisor', slug: 'financial-advisor', age_min: 30, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Build credibility and attract affluent clients. Get a FREE professional financial advisor website mockup.' },
  { name: 'HVAC', slug: 'hvac', age_min: 28, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'When homeowners need HVAC service, they search online first. Be the company they find. Get a FREE website mockup.' },
  { name: 'Lawyer', slug: 'lawyer', age_min: 30, age_max: 60,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Potential clients research lawyers online. Stand out with a professional website. Get a FREE custom mockup.' },
  { name: 'Personal Trainer', slug: 'personal-trainer', age_min: 24, age_max: 50,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Attract premium clients with a personal trainer website that showcases your results. Get a FREE mockup.' },
  { name: 'Plumber', slug: 'plumber', age_min: 28, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Homeowners need to trust their plumber. Build that trust with a professional website. Get a FREE mockup.' },
  { name: 'Real Estate', slug: 'real-estate', age_min: 26, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'In real estate, your online presence IS your brand. Get a FREE stunning website mockup.' },
  { name: 'Restaurant', slug: 'restaurant', age_min: 28, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Hungry customers are searching for restaurants right now. Get a FREE mouth-watering website mockup.' },
  { name: 'Roofer', slug: 'roofer', age_min: 28, age_max: 58,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Homeowners research roofers before they call. Win their trust with a professional website. Get a FREE mockup.' },
  { name: 'Wedding Photographer', slug: 'wedding-photographer', age_min: 24, age_max: 50,
    headline: 'Get a Free Website Mockup',
    primaryText: 'Brides are searching for their perfect photographer. Showcase your stunning work. Get a FREE website mockup.' }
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

// Create a lead form
async function createLeadForm(industry) {
  const params = {
    name: `${industry.name} - Website Lead Form`,
    questions: JSON.stringify([
      { type: 'FULL_NAME' },
      { type: 'EMAIL' },
      { type: 'PHONE' }
    ]),
    privacy_policy: JSON.stringify({ url: 'https://advancedmarketing.co/privacy' }),
    follow_up_action_url: `https://website.advancedmarketing.co/${industry.slug}/`
  };

  return fbApiRequest(`${PAGE_ID}/leadgen_forms`, 'POST', params);
}

// Create campaign with OUTCOME_LEADS objective
async function createLeadCampaign(industry) {
  const params = {
    name: `${industry.name} - Lead Gen`,
    objective: 'OUTCOME_LEADS',
    status: 'PAUSED',
    special_ad_categories: '[]',
    is_adset_budget_sharing_enabled: 'false'
  };
  return fbApiRequest(`${AD_ACCOUNT_ID}/campaigns`, 'POST', params);
}

// Create ad set for leads
async function createLeadAdSet(industry, campaignId) {
  const params = {
    name: `${industry.name} - Lead Ad Set`,
    campaign_id: campaignId,
    daily_budget: '500',
    billing_event: 'IMPRESSIONS',
    optimization_goal: 'LEAD_GENERATION',
    bid_strategy: 'LOWEST_COST_WITHOUT_CAP',
    targeting: JSON.stringify({
      geo_locations: { countries: ['US'] },
      age_min: industry.age_min,
      age_max: industry.age_max,
      publisher_platforms: ['facebook', 'instagram'],
      facebook_positions: ['feed'],
      instagram_positions: ['stream']
    }),
    status: 'PAUSED',
    promoted_object: JSON.stringify({ page_id: PAGE_ID })
  };
  return fbApiRequest(`${AD_ACCOUNT_ID}/adsets`, 'POST', params);
}

// Main execution
async function main() {
  console.log('=== Step 1: Creating Lead Forms ===\n');

  const formResults = {};
  for (const industry of industries) {
    console.log(`${industry.name}: Creating lead form...`);
    const result = await createLeadForm(industry);
    if (result.id) {
      console.log(`   Form ID: ${result.id}`);
      formResults[industry.name] = result.id;
    } else {
      console.log(`   Error: ${result.error?.error_user_msg || result.error?.message || JSON.stringify(result)}`);
    }
    await new Promise(r => setTimeout(r, 500));
  }

  console.log('\n=== Step 2: Creating Campaigns and Ad Sets ===\n');

  const results = [];

  for (const industry of industries) {
    console.log(`\n${industry.name}:`);

    // Create campaign
    console.log('   Creating campaign...');
    const campaign = await createLeadCampaign(industry);
    if (campaign.error) {
      console.log(`   Campaign Error: ${campaign.error.error_user_msg || campaign.error.message}`);
      results.push({ name: industry.name, error: campaign.error.message });
      continue;
    }
    console.log(`   Campaign ID: ${campaign.id}`);

    // Create ad set
    console.log('   Creating ad set...');
    const adSet = await createLeadAdSet(industry, campaign.id);
    if (adSet.error) {
      console.log(`   Ad Set Error: ${adSet.error.error_user_msg || adSet.error.message}`);
      results.push({
        name: industry.name,
        campaignId: campaign.id,
        formId: formResults[industry.name],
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
      formId: formResults[industry.name],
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
  const formsCreated = Object.keys(formResults).length;
  const successful = results.filter(r => r.success);
  const failed = results.filter(r => r.error);

  console.log(`Lead Forms Created: ${formsCreated}/15`);
  console.log(`Campaigns & Ad Sets Created: ${successful.length}/15`);

  if (successful.length > 0) {
    console.log('\nSuccessful:');
    successful.forEach(r => console.log(`   - ${r.name}: Campaign ${r.campaignId}, AdSet ${r.adSetId}, Form ${r.formId || 'N/A'}`));
  }

  if (failed.length > 0) {
    console.log(`\nFailed: ${failed.length}/15`);
    failed.forEach(r => console.log(`   - ${r.name}: ${r.error}`));
  }

  // Save results
  fs.writeFileSync('lead_campaigns.json', JSON.stringify(results, null, 2));
  console.log('\nResults saved to lead_campaigns.json');

  if (successful.length > 0) {
    console.log('\nDaily Budget: $' + (successful.length * 5) + '/day');
    console.log('\nNote: Campaigns are PAUSED. Ad creatives need to be created.');
    console.log('The Facebook app must be in Live mode to create ad creatives.');
  }
}

main().catch(console.error);
