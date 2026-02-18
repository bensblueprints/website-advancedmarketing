const https = require('https');

// Configuration
const ACCESS_TOKEN = 'EAAKJuvYZBJbgBQpCZAdughfZC4VrLQaozR8eJIQ0EW6TJ4gyXgUDeGrbzPET8mhFalgA8SuYSxdvYj9wFMY7QZBinRJbY11U1GMX06ZBsK1pz8YVAzjFd3eAtZCHmmLdZClMgZA0cZBnlRZAW7LYItiRyCuZCdJXnS2fEeEpGWBYtGZCPschTcBKAwNqe6zJsnnK79SZAyjZBt8PlVFEYO65ZBMxZAmAPDBj3TSq1ETYykc8pSGZBmjjfkrA2rWKWJ5uNXOfOOp7RXY4FMiuUNAAKwcq6niOPXAbHm9L4taxXmWKMnA9cMZCbm498RkO4zv2z6tnHQ0oMZD';
const AD_ACCOUNT_ID = 'act_2270551216699904';
const PAGE_ID = '936545672876282';

// Campaigns with ad sets already created
const campaigns = [
  { name: 'Accountant', adSetId: '120238804743260430', formId: '880166834623159', slug: 'accountant',
    headline: 'Grow Your Accounting Practice',
    primaryText: 'Tired of chasing clients? Get a website that brings them to you. Professional accounting websites that convert visitors into booked appointments.',
    description: 'Custom websites for accountants & CPAs' },
  { name: 'Aesthetician', adSetId: '120238804745070430', formId: '2014417445792042', slug: 'aesthetician',
    headline: 'Book More Beauty Clients',
    primaryText: 'Your beauty business deserves a stunning online presence. Get a website that showcases your work and fills your appointment book.',
    description: 'Websites for spas & beauty professionals' },
  { name: 'Auto Repair', adSetId: '120238804746950430', formId: '2218585905303289', slug: 'auto-repair',
    headline: 'Fill Your Service Bays',
    primaryText: 'Stop losing customers to shops with better websites. Get a professional auto repair website that builds trust and drives appointments.',
    description: 'Websites for auto repair shops' },
  { name: 'Chiropractor', adSetId: '120238804753830430', formId: '1600695354507188', slug: 'chiropractor',
    headline: 'Grow Your Chiropractic Practice',
    primaryText: 'Attract more patients with a website built for chiropractors. Showcase your expertise and make booking easy.',
    description: 'Professional websites for chiropractors' },
  { name: 'Dentist', adSetId: '120238804767980430', formId: '1545368766541621', slug: 'dentist',
    headline: 'Fill Your Dental Chairs',
    primaryText: 'New patients are searching for dentists online. Make sure they find YOU with a professional dental website that converts.',
    description: 'Custom websites for dental practices' },
  { name: 'Doctor', adSetId: '120238804768810430', formId: '2095386554542577', slug: 'doctor',
    headline: 'Attract More Patients Online',
    primaryText: 'Your medical practice needs a website that reflects your expertise. Build patient trust and fill your schedule.',
    description: 'Websites for medical practices' },
  { name: 'Financial Advisor', adSetId: '120238804769370430', formId: '1259805429395495', slug: 'financial-advisor',
    headline: 'Attract High-Value Clients',
    primaryText: 'Build credibility and attract affluent clients with a professional financial advisor website that showcases your expertise.',
    description: 'Websites for financial advisors' },
  { name: 'HVAC', adSetId: '120238804770260430', formId: '1398752761730970', slug: 'hvac',
    headline: 'More HVAC Service Calls',
    primaryText: 'When homeowners need AC repair, they search online first. Be the HVAC company they find with a professional website.',
    description: 'Websites for HVAC contractors' },
  { name: 'Lawyer', adSetId: '120238804771650430', formId: '1664887084493871', slug: 'lawyer',
    headline: 'Attract More Legal Clients',
    primaryText: 'Potential clients are researching lawyers online. Stand out with a professional law firm website that builds trust.',
    description: 'Websites for law firms & attorneys' },
  { name: 'Personal Trainer', adSetId: '120238804773050430', formId: '1629528248201426', slug: 'personal-trainer',
    headline: 'Fill Your Training Schedule',
    primaryText: 'Stop competing on price. Attract premium clients with a personal trainer website that showcases your results.',
    description: 'Websites for fitness professionals' },
  { name: 'Plumber', adSetId: '120238804774230430', formId: '2617969011917629', slug: 'plumber',
    headline: 'Get More Plumbing Jobs',
    primaryText: 'Homeowners need to trust their plumber. Build that trust instantly with a professional plumbing website.',
    description: 'Websites for plumbing contractors' },
  { name: 'Real Estate', adSetId: '120238804775180430', formId: '1221894229423964', slug: 'real-estate',
    headline: 'Win More Listings',
    primaryText: 'In real estate, your online presence IS your brand. Get a stunning website that impresses sellers and attracts buyers.',
    description: 'Websites for real estate agents' },
  { name: 'Restaurant', adSetId: '120238804775750430', formId: '1226900855579227', slug: 'restaurant',
    headline: 'Fill More Tables Tonight',
    primaryText: 'Hungry customers are searching for restaurants right now. Make sure they find yours with a mouth-watering website.',
    description: 'Websites for restaurants & cafes' },
  { name: 'Roofer', adSetId: '120238804776960430', formId: '888508210568622', slug: 'roofer',
    headline: 'Book More Roofing Jobs',
    primaryText: 'Homeowners research roofers before they call. Win their trust with a professional roofing website that showcases your work.',
    description: 'Websites for roofing contractors' },
  { name: 'Wedding Photographer', adSetId: '120238804777520430', formId: '918392247505639', slug: 'wedding-photographer',
    headline: 'Book More Weddings',
    primaryText: 'Brides are searching for their perfect photographer. Showcase your stunning work with a website that books more weddings.',
    description: 'Websites for wedding photographers' }
];

// Helper function to make Facebook API requests
function fbApiRequest(endpoint, method, params = {}) {
  return new Promise((resolve, reject) => {
    params.access_token = ACCESS_TOKEN;
    const queryString = new URLSearchParams(params).toString();
    const url = method === 'GET' ? `${endpoint}?${queryString}` : endpoint;
    const postData = method !== 'GET' ? queryString : '';

    const options = {
      hostname: 'graph.facebook.com',
      path: `/v24.0/${url}`,
      method: method,
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    };

    if (postData) {
      options.headers['Content-Length'] = Buffer.byteLength(postData);
    }

    const req = https.request(options, (res) => {
      let responseData = '';
      res.on('data', chunk => responseData += chunk);
      res.on('end', () => {
        try {
          const result = JSON.parse(responseData);
          resolve(result);
        } catch (e) {
          reject(e);
        }
      });
    });
    req.on('error', reject);
    if (postData) req.write(postData);
    req.end();
  });
}

// Create ad creative
async function createAdCreative(campaign) {
  const objectStorySpec = {
    page_id: PAGE_ID,
    link_data: {
      call_to_action: {
        type: 'LEARN_MORE',
        value: { lead_gen_form_id: campaign.formId }
      },
      description: campaign.description,
      link: `https://website.advancedmarketing.co/${campaign.slug}/`,
      message: campaign.primaryText,
      name: campaign.headline
    }
  };

  const params = {
    name: `${campaign.name} - Creative`,
    object_story_spec: JSON.stringify(objectStorySpec)
  };

  return fbApiRequest(`${AD_ACCOUNT_ID}/adcreatives`, 'POST', params);
}

// Create an ad
async function createAd(campaign, creativeId) {
  const params = {
    name: `${campaign.name} - Lead Ad`,
    adset_id: campaign.adSetId,
    creative: JSON.stringify({ creative_id: creativeId }),
    status: 'PAUSED'
  };

  return fbApiRequest(`${AD_ACCOUNT_ID}/ads`, 'POST', params);
}

// Main function
async function finishAds() {
  console.log('Finishing ad setup for 15 campaigns...\n');
  console.log('NOTE: Make sure your Facebook app is in LIVE mode before running!\n');

  const results = [];

  for (const campaign of campaigns) {
    console.log(`\n${campaign.name}...`);
    console.log(`   Ad Set ID: ${campaign.adSetId}`);

    try {
      // Create Creative
      console.log('   Creating creative...');
      const creative = await createAdCreative(campaign);
      if (creative.error) {
        console.log(`   Creative Error: ${creative.error.error_user_msg || creative.error.message}`);
        results.push({ ...campaign, error: creative.error.message });
        continue;
      }
      console.log(`   Creative: ${creative.id}`);

      // Create Ad
      console.log('   Creating ad...');
      const ad = await createAd(campaign, creative.id);
      if (ad.error) {
        console.log(`   Ad Error: ${ad.error.message}`);
        results.push({ ...campaign, creativeId: creative.id, error: ad.error.message });
        continue;
      }
      console.log(`   Ad: ${ad.id}`);

      results.push({
        name: campaign.name,
        adSetId: campaign.adSetId,
        creativeId: creative.id,
        adId: ad.id,
        success: true
      });

      console.log(`   Complete!`);

      // Delay to avoid rate limiting
      await new Promise(r => setTimeout(r, 500));

    } catch (error) {
      console.log(`   Error: ${error.message}`);
      results.push({ ...campaign, error: error.message });
    }
  }

  // Summary
  console.log('\n\n========== SUMMARY ==========\n');
  const successful = results.filter(r => r.success);
  const failed = results.filter(r => r.error);

  console.log(`Successful: ${successful.length}/15`);
  successful.forEach(r => console.log(`   - ${r.name}`));

  if (failed.length > 0) {
    console.log(`\nFailed: ${failed.length}/15`);
    failed.forEach(r => console.log(`   - ${r.name}: ${r.error}`));
  }

  console.log('\nTotal Daily Budget: $' + (successful.length * 5));
  console.log('\nAll ads are PAUSED. Activate in Facebook Ads Manager when ready.');

  // Save results
  require('fs').writeFileSync('ad_campaigns_final.json', JSON.stringify(results, null, 2));
  console.log('\nResults saved to ad_campaigns_final.json');
}

finishAds().catch(console.error);
