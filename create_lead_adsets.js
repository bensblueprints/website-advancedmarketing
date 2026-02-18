const https = require('https');
const fs = require('fs');

// Configuration
const ACCESS_TOKEN = 'EAAKJuvYZBJbgBQpCZAdughfZC4VrLQaozR8eJIQ0EW6TJ4gyXgUDeGrbzPET8mhFalgA8SuYSxdvYj9wFMY7QZBinRJbY11U1GMX06ZBsK1pz8YVAzjFd3eAtZCHmmLdZClMgZA0cZBnlRZAW7LYItiRyCuZCdJXnS2fEeEpGWBYtGZCPschTcBKAwNqe6zJsnnK79SZAyjZBt8PlVFEYO65ZBMxZAmAPDBj3TSq1ETYykc8pSGZBmjjfkrA2rWKWJ5uNXOfOOp7RXY4FMiuUNAAKwcq6niOPXAbHm9L4taxXmWKMnA9cMZCbm498RkO4zv2z6tnHQ0oMZD';
const AD_ACCOUNT_ID = 'act_2270551216699904';
const PAGE_ID = '936545672876282';

// Campaign IDs created in the previous run
const campaigns = [
  { name: 'Accountant', campaignId: '120238806797870430', slug: 'accountant', age_min: 28, age_max: 60 },
  { name: 'Aesthetician', campaignId: '120238806798110430', slug: 'aesthetician', age_min: 25, age_max: 55 },
  { name: 'Auto Repair', campaignId: '120238806798630430', slug: 'auto-repair', age_min: 30, age_max: 60 },
  { name: 'Chiropractor', campaignId: '120238806798730430', slug: 'chiropractor', age_min: 28, age_max: 58 },
  { name: 'Dentist', campaignId: '120238806799040430', slug: 'dentist', age_min: 28, age_max: 60 },
  { name: 'Doctor', campaignId: '120238806799480430', slug: 'doctor', age_min: 30, age_max: 60 },
  { name: 'Financial Advisor', campaignId: '120238806799700430', slug: 'financial-advisor', age_min: 30, age_max: 60 },
  { name: 'HVAC', campaignId: '120238806799860430', slug: 'hvac', age_min: 28, age_max: 58 },
  { name: 'Lawyer', campaignId: '120238806800190430', slug: 'lawyer', age_min: 30, age_max: 60 },
  { name: 'Personal Trainer', campaignId: '120238806800410430', slug: 'personal-trainer', age_min: 24, age_max: 50 },
  { name: 'Plumber', campaignId: '120238806800670430', slug: 'plumber', age_min: 28, age_max: 58 },
  { name: 'Real Estate', campaignId: '120238806801250430', slug: 'real-estate', age_min: 26, age_max: 58 },
  { name: 'Restaurant', campaignId: '120238806801400430', slug: 'restaurant', age_min: 28, age_max: 58 },
  { name: 'Roofer', campaignId: '120238806801590430', slug: 'roofer', age_min: 28, age_max: 58 },
  { name: 'Wedding Photographer', campaignId: '120238806801890430', slug: 'wedding-photographer', age_min: 24, age_max: 50 }
];

// API request helper
function fbApiRequest(endpoint, method, params = {}) {
  return new Promise((resolve, reject) => {
    params.access_token = ACCESS_TOKEN;

    let postData = '';
    let url = endpoint;

    if (method === 'GET') {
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

// Get existing lead forms
async function getExistingLeadForms() {
  const result = await fbApiRequest(`${PAGE_ID}/leadgen_forms`, 'GET', { limit: 50 });
  return result.data || [];
}

// Create ad set for leads with targeting_automation
async function createLeadAdSet(campaign) {
  const params = {
    name: `${campaign.name} - Lead Ad Set`,
    campaign_id: campaign.campaignId,
    daily_budget: '500',
    billing_event: 'IMPRESSIONS',
    optimization_goal: 'LEAD_GENERATION',
    bid_strategy: 'LOWEST_COST_WITHOUT_CAP',
    targeting: JSON.stringify({
      geo_locations: { countries: ['US'] },
      age_min: campaign.age_min,
      age_max: campaign.age_max,
      publisher_platforms: ['facebook', 'instagram'],
      facebook_positions: ['feed'],
      instagram_positions: ['stream'],
      targeting_automation: { advantage_audience: 0 }
    }),
    status: 'PAUSED',
    promoted_object: JSON.stringify({ page_id: PAGE_ID })
  };
  return fbApiRequest(`${AD_ACCOUNT_ID}/adsets`, 'POST', params);
}

// Main execution
async function main() {
  console.log('=== Fetching Existing Lead Forms ===\n');

  const existingForms = await getExistingLeadForms();
  console.log(`Found ${existingForms.length} existing lead forms:`);

  const formMap = {};
  existingForms.forEach(f => {
    console.log(`   - ${f.name} (${f.id})`);
    // Map form to industry
    for (const campaign of campaigns) {
      if (f.name && f.name.toLowerCase().includes(campaign.name.toLowerCase())) {
        formMap[campaign.name] = f.id;
      }
    }
  });

  console.log('\n=== Creating Ad Sets ===\n');

  const results = [];

  for (const campaign of campaigns) {
    console.log(`${campaign.name}:`);
    console.log(`   Campaign ID: ${campaign.campaignId}`);

    const adSet = await createLeadAdSet(campaign);
    if (adSet.error) {
      console.log(`   Ad Set Error: ${adSet.error.error_user_msg || adSet.error.message}`);
      results.push({
        ...campaign,
        formId: formMap[campaign.name],
        error: adSet.error.message
      });
      continue;
    }
    console.log(`   Ad Set ID: ${adSet.id}`);

    results.push({
      name: campaign.name,
      slug: campaign.slug,
      campaignId: campaign.campaignId,
      adSetId: adSet.id,
      formId: formMap[campaign.name],
      age_min: campaign.age_min,
      age_max: campaign.age_max,
      success: true
    });

    console.log(`   Form ID: ${formMap[campaign.name] || 'Not found'}`);
    console.log(`   Complete!`);
    await new Promise(r => setTimeout(r, 500));
  }

  // Summary
  console.log('\n\n========== SUMMARY ==========\n');
  const successful = results.filter(r => r.success);
  const failed = results.filter(r => r.error);

  console.log(`Ad Sets Created: ${successful.length}/15`);

  if (successful.length > 0) {
    console.log('\nSuccessful:');
    successful.forEach(r => console.log(`   - ${r.name}: AdSet ${r.adSetId}, Form ${r.formId || 'N/A'}`));
  }

  if (failed.length > 0) {
    console.log(`\nFailed: ${failed.length}/15`);
    failed.forEach(r => console.log(`   - ${r.name}: ${r.error}`));
  }

  // Save results
  fs.writeFileSync('lead_campaigns_final.json', JSON.stringify(results, null, 2));
  console.log('\nResults saved to lead_campaigns_final.json');

  console.log('\nDaily Budget: $' + (successful.length * 5) + '/day');
  console.log('\nNote: Ad creatives need to be created once the Facebook app is in Live mode.');
}

main().catch(console.error);
