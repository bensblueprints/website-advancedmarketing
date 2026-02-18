const https = require('https');

// Configuration
const ACCESS_TOKEN = 'EAAKJuvYZBJbgBQpCZAdughfZC4VrLQaozR8eJIQ0EW6TJ4gyXgUDeGrbzPET8mhFalgA8SuYSxdvYj9wFMY7QZBinRJbY11U1GMX06ZBsK1pz8YVAzjFd3eAtZCHmmLdZClMgZA0cZBnlRZAW7LYItiRyCuZCdJXnS2fEeEpGWBYtGZCPschTcBKAwNqe6zJsnnK79SZAyjZBt8PlVFEYO65ZBMxZAmAPDBj3TSq1ETYykc8pSGZBmjjfkrA2rWKWJ5uNXOfOOp7RXY4FMiuUNAAKwcq6niOPXAbHm9L4taxXmWKMnA9cMZCbm498RkO4zv2z6tnHQ0oMZD';
const AD_ACCOUNT_ID = 'act_2270551216699904'; // Just Featured
const PAGE_ID = '936545672876282'; // Advanced Marketing Community
const PIXEL_ID = '1397025095456457';
const DAILY_BUDGET = 500; // $5 in cents

// Industry configurations with targeting and ad copy
const industries = [
  {
    slug: 'accountant',
    name: 'Accountant',
    formId: '880166834623159',
    headline: 'Grow Your Accounting Practice',
    primaryText: '📊 Tired of chasing clients? Get a website that brings them to you. Professional accounting websites that convert visitors into booked appointments.',
    description: 'Custom websites for accountants & CPAs',
    targeting: {
      interests: [
        { id: '6003384248805', name: 'Accountant' },
        { id: '6003020834693', name: 'Small business' },
        { id: '6003349442805', name: 'Bookkeeping' }
      ],
      age_min: 28,
      age_max: 60
    }
  },
  {
    slug: 'aesthetician',
    name: 'Aesthetician',
    formId: '2014417445792042',
    headline: 'Book More Beauty Clients',
    primaryText: '✨ Your beauty business deserves a stunning online presence. Get a website that showcases your work and fills your appointment book.',
    description: 'Websites for spas & beauty professionals',
    targeting: {
      interests: [
        { id: '6003397425735', name: 'Beauty salon' },
        { id: '6003106866499', name: 'Skin care' },
        { id: '6003277229371', name: 'Cosmetology' }
      ],
      age_min: 25,
      age_max: 55
    }
  },
  {
    slug: 'auto-repair',
    name: 'Auto Repair',
    formId: '2218585905303289',
    headline: 'Fill Your Service Bays',
    primaryText: '🔧 Stop losing customers to shops with better websites. Get a professional auto repair website that builds trust and drives appointments.',
    description: 'Websites for auto repair shops',
    targeting: {
      interests: [
        { id: '6003266142981', name: 'Automobile repair shop' },
        { id: '6003349335405', name: 'Auto mechanic' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 30,
      age_max: 60
    }
  },
  {
    slug: 'chiropractor',
    name: 'Chiropractor',
    formId: '1600695354507188',
    headline: 'Grow Your Chiropractic Practice',
    primaryText: '🏥 Attract more patients with a website built for chiropractors. Showcase your expertise and make booking easy.',
    description: 'Professional websites for chiropractors',
    targeting: {
      interests: [
        { id: '6003384248805', name: 'Chiropractic' },
        { id: '6003476182657', name: 'Health care' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 28,
      age_max: 58
    }
  },
  {
    slug: 'dentist',
    name: 'Dentist',
    formId: '1545368766541621',
    headline: 'Fill Your Dental Chairs',
    primaryText: '🦷 New patients are searching for dentists online. Make sure they find YOU with a professional dental website that converts.',
    description: 'Custom websites for dental practices',
    targeting: {
      interests: [
        { id: '6003139368421', name: 'Dentistry' },
        { id: '6003476182657', name: 'Health care' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 28,
      age_max: 60
    }
  },
  {
    slug: 'doctor',
    name: 'Doctor',
    formId: '2095386554542577',
    headline: 'Attract More Patients Online',
    primaryText: '👨‍⚕️ Your medical practice needs a website that reflects your expertise. Build patient trust and fill your schedule.',
    description: 'Websites for medical practices',
    targeting: {
      interests: [
        { id: '6003476182657', name: 'Health care' },
        { id: '6003384248805', name: 'Physician' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 30,
      age_max: 60
    }
  },
  {
    slug: 'financial-advisor',
    name: 'Financial Advisor',
    formId: '1259805429395495',
    headline: 'Attract High-Value Clients',
    primaryText: '💰 Build credibility and attract affluent clients with a professional financial advisor website that showcases your expertise.',
    description: 'Websites for financial advisors',
    targeting: {
      interests: [
        { id: '6003107902433', name: 'Financial adviser' },
        { id: '6003384248805', name: 'Investment' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 30,
      age_max: 60
    }
  },
  {
    slug: 'hvac',
    name: 'HVAC',
    formId: '1398752761730970',
    headline: 'More HVAC Service Calls',
    primaryText: '❄️ When homeowners need AC repair, they search online first. Be the HVAC company they find with a professional website.',
    description: 'Websites for HVAC contractors',
    targeting: {
      interests: [
        { id: '6003349335405', name: 'HVAC' },
        { id: '6003384248805', name: 'Contractor' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 28,
      age_max: 58
    }
  },
  {
    slug: 'lawyer',
    name: 'Lawyer',
    formId: '1664887084493871',
    headline: 'Attract More Legal Clients',
    primaryText: '⚖️ Potential clients are researching lawyers online. Stand out with a professional law firm website that builds trust.',
    description: 'Websites for law firms & attorneys',
    targeting: {
      interests: [
        { id: '6003384248805', name: 'Lawyer' },
        { id: '6003349335405', name: 'Law firm' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 30,
      age_max: 60
    }
  },
  {
    slug: 'personal-trainer',
    name: 'Personal Trainer',
    formId: '1629528248201426',
    headline: 'Fill Your Training Schedule',
    primaryText: '💪 Stop competing on price. Attract premium clients with a personal trainer website that showcases your results.',
    description: 'Websites for fitness professionals',
    targeting: {
      interests: [
        { id: '6003384248805', name: 'Personal trainer' },
        { id: '6003139266461', name: 'Physical fitness' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 24,
      age_max: 50
    }
  },
  {
    slug: 'plumber',
    name: 'Plumber',
    formId: '2617969011917629',
    headline: 'Get More Plumbing Jobs',
    primaryText: '🔧 Homeowners need to trust their plumber. Build that trust instantly with a professional plumbing website.',
    description: 'Websites for plumbing contractors',
    targeting: {
      interests: [
        { id: '6003349335405', name: 'Plumber' },
        { id: '6003384248805', name: 'Contractor' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 28,
      age_max: 58
    }
  },
  {
    slug: 'real-estate',
    name: 'Real Estate',
    formId: '1221894229423964',
    headline: 'Win More Listings',
    primaryText: '🏠 In real estate, your online presence IS your brand. Get a stunning website that impresses sellers and attracts buyers.',
    description: 'Websites for real estate agents',
    targeting: {
      interests: [
        { id: '6003384248805', name: 'Real estate agent' },
        { id: '6003349335405', name: 'Real estate broker' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 26,
      age_max: 58
    }
  },
  {
    slug: 'restaurant',
    name: 'Restaurant',
    formId: '1226900855579227',
    headline: 'Fill More Tables Tonight',
    primaryText: '🍽️ Hungry customers are searching for restaurants right now. Make sure they find yours with a mouth-watering website.',
    description: 'Websites for restaurants & cafes',
    targeting: {
      interests: [
        { id: '6003384248805', name: 'Restaurant' },
        { id: '6003349335405', name: 'Food service' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 28,
      age_max: 58
    }
  },
  {
    slug: 'roofer',
    name: 'Roofer',
    formId: '888508210568622',
    headline: 'Book More Roofing Jobs',
    primaryText: '🏠 Homeowners research roofers before they call. Win their trust with a professional roofing website that showcases your work.',
    description: 'Websites for roofing contractors',
    targeting: {
      interests: [
        { id: '6003349335405', name: 'Roofing' },
        { id: '6003384248805', name: 'Contractor' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 28,
      age_max: 58
    }
  },
  {
    slug: 'wedding-photographer',
    name: 'Wedding Photographer',
    formId: '918392247505639',
    headline: 'Book More Weddings',
    primaryText: '📸 Brides are searching for their perfect photographer. Showcase your stunning work with a website that books more weddings.',
    description: 'Websites for wedding photographers',
    targeting: {
      interests: [
        { id: '6003384248805', name: 'Wedding photography' },
        { id: '6003349335405', name: 'Photography' },
        { id: '6003020834693', name: 'Small business' }
      ],
      age_min: 24,
      age_max: 50
    }
  }
];

// Helper function to make Facebook API requests
function fbApiRequest(endpoint, method, data) {
  return new Promise((resolve, reject) => {
    const postData = data ? JSON.stringify(data) : '';

    const options = {
      hostname: 'graph.facebook.com',
      path: `/v24.0/${endpoint}`,
      method: method,
      headers: {
        'Content-Type': 'application/json'
      }
    };

    const req = https.request(options, (res) => {
      let responseData = '';
      res.on('data', chunk => responseData += chunk);
      res.on('end', () => {
        try {
          const result = JSON.parse(responseData);
          if (result.error) {
            console.error(`API Error: ${result.error.message}`);
            resolve({ error: result.error });
          } else {
            resolve(result);
          }
        } catch (e) {
          reject(e);
        }
      });
    });
    req.on('error', reject);
    if (postData && method !== 'GET') req.write(postData);
    req.end();
  });
}

// Create a campaign
async function createCampaign(industry) {
  const params = new URLSearchParams({
    name: `${industry.name} - Lead Gen - Website Design`,
    objective: 'OUTCOME_LEADS',
    status: 'PAUSED', // Start paused, activate after review
    special_ad_categories: '[]',
    is_adset_budget_sharing_enabled: 'false',
    access_token: ACCESS_TOKEN
  });

  const response = await fbApiRequest(`${AD_ACCOUNT_ID}/campaigns?${params}`, 'POST');
  return response;
}

// Create an ad set
async function createAdSet(industry, campaignId) {
  const params = new URLSearchParams({
    name: `${industry.name} - Targeting`,
    campaign_id: campaignId,
    billing_event: 'IMPRESSIONS',
    optimization_goal: 'LEAD_GENERATION',
    daily_budget: DAILY_BUDGET.toString(),
    bid_strategy: 'LOWEST_COST_WITHOUT_CAP',
    status: 'PAUSED',
    targeting: JSON.stringify({
      geo_locations: {
        countries: ['US']
      },
      age_min: industry.targeting.age_min,
      age_max: industry.targeting.age_max,
      publisher_platforms: ['facebook', 'instagram'],
      facebook_positions: ['feed', 'instant_article', 'marketplace'],
      instagram_positions: ['stream', 'story', 'explore'],
      flexible_spec: [{
        interests: industry.targeting.interests
      }]
    }),
    promoted_object: JSON.stringify({
      page_id: PAGE_ID
    }),
    access_token: ACCESS_TOKEN
  });

  const response = await fbApiRequest(`${AD_ACCOUNT_ID}/adsets?${params}`, 'POST');
  return response;
}

// Create ad creative
async function createAdCreative(industry) {
  const params = new URLSearchParams({
    name: `${industry.name} - Creative`,
    object_story_spec: JSON.stringify({
      page_id: PAGE_ID,
      link_data: {
        call_to_action: {
          type: 'LEARN_MORE',
          value: {
            lead_gen_form_id: industry.formId
          }
        },
        description: industry.description,
        link: `https://website.advancedmarketing.co/${industry.slug}/`,
        message: industry.primaryText,
        name: industry.headline
      }
    }),
    access_token: ACCESS_TOKEN
  });

  const response = await fbApiRequest(`${AD_ACCOUNT_ID}/adcreatives?${params}`, 'POST');
  return response;
}

// Create an ad
async function createAd(industry, adSetId, creativeId) {
  const params = new URLSearchParams({
    name: `${industry.name} - Ad`,
    adset_id: adSetId,
    creative: JSON.stringify({ creative_id: creativeId }),
    status: 'PAUSED',
    access_token: ACCESS_TOKEN
  });

  const response = await fbApiRequest(`${AD_ACCOUNT_ID}/ads?${params}`, 'POST');
  return response;
}

// Main function to create all ads
async function createAllAds() {
  console.log('🚀 Starting ad creation for 15 industries...\n');
  console.log(`Budget: $${DAILY_BUDGET/100}/day per industry = $${(DAILY_BUDGET/100) * 15}/day total\n`);

  const results = [];

  for (const industry of industries) {
    console.log(`\n📍 Creating ads for ${industry.name}...`);

    try {
      // Step 1: Create Campaign
      console.log('  1. Creating campaign...');
      const campaign = await createCampaign(industry);
      if (campaign.error) {
        results.push({ industry: industry.name, error: campaign.error.message });
        continue;
      }
      console.log(`     Campaign ID: ${campaign.id}`);

      // Step 2: Create Ad Set
      console.log('  2. Creating ad set with targeting...');
      const adSet = await createAdSet(industry, campaign.id);
      if (adSet.error) {
        results.push({ industry: industry.name, campaignId: campaign.id, error: adSet.error.message });
        continue;
      }
      console.log(`     Ad Set ID: ${adSet.id}`);

      // Step 3: Create Creative
      console.log('  3. Creating ad creative...');
      const creative = await createAdCreative(industry);
      if (creative.error) {
        results.push({ industry: industry.name, campaignId: campaign.id, adSetId: adSet.id, error: creative.error.message });
        continue;
      }
      console.log(`     Creative ID: ${creative.id}`);

      // Step 4: Create Ad
      console.log('  4. Creating ad...');
      const ad = await createAd(industry, adSet.id, creative.id);
      if (ad.error) {
        results.push({ industry: industry.name, campaignId: campaign.id, adSetId: adSet.id, creativeId: creative.id, error: ad.error.message });
        continue;
      }
      console.log(`     Ad ID: ${ad.id}`);

      results.push({
        industry: industry.name,
        campaignId: campaign.id,
        adSetId: adSet.id,
        creativeId: creative.id,
        adId: ad.id,
        success: true
      });

      console.log(`  ✅ ${industry.name} complete!`);

      // Small delay to avoid rate limiting
      await new Promise(r => setTimeout(r, 1000));

    } catch (error) {
      console.error(`  ❌ Error: ${error.message}`);
      results.push({ industry: industry.name, error: error.message });
    }
  }

  // Summary
  console.log('\n\n========== SUMMARY ==========\n');

  const successful = results.filter(r => r.success);
  const failed = results.filter(r => r.error);

  console.log(`✅ Successful: ${successful.length}/15`);
  successful.forEach(r => {
    console.log(`   - ${r.industry}: Campaign ${r.campaignId}`);
  });

  if (failed.length > 0) {
    console.log(`\n❌ Failed: ${failed.length}/15`);
    failed.forEach(r => {
      console.log(`   - ${r.industry}: ${r.error}`);
    });
  }

  console.log('\n⚠️  Note: All campaigns are PAUSED. Review in Ads Manager before activating.');
  console.log('   To activate, change status from PAUSED to ACTIVE in Facebook Ads Manager.\n');

  // Save results
  const fs = require('fs');
  fs.writeFileSync('ad_campaigns_created.json', JSON.stringify(results, null, 2));
  console.log('Results saved to ad_campaigns_created.json');

  return results;
}

createAllAds().catch(console.error);
