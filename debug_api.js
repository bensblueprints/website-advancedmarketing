const https = require('https');

const ACCESS_TOKEN = 'EAAKJuvYZBJbgBQpCZAdughfZC4VrLQaozR8eJIQ0EW6TJ4gyXgUDeGrbzPET8mhFalgA8SuYSxdvYj9wFMY7QZBinRJbY11U1GMX06ZBsK1pz8YVAzjFd3eAtZCHmmLdZClMgZA0cZBnlRZAW7LYItiRyCuZCdJXnS2fEeEpGWBYtGZCPschTcBKAwNqe6zJsnnK79SZAyjZBt8PlVFEYO65ZBMxZAmAPDBj3TSq1ETYykc8pSGZBmjjfkrA2rWKWJ5uNXOfOOp7RXY4FMiuUNAAKwcq6niOPXAbHm9L4taxXmWKMnA9cMZCbm498RkO4zv2z6tnHQ0oMZD';
const AD_ACCOUNT_ID = 'act_2270551216699904';
const PAGE_ID = '936545672876282';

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

    console.log(`\nRequest: ${method} ${options.path}`);
    if (postData) console.log(`Data: ${postData.substring(0, 500)}...`);

    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        console.log(`Response (${res.statusCode}): ${data.substring(0, 1000)}`);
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

async function test() {
  console.log('=== Testing Campaign Creation ===');

  const campaignParams = {
    name: 'Test Lead Campaign',
    objective: 'OUTCOME_LEADS',
    status: 'PAUSED',
    special_ad_categories: '[]'
  };

  const campaign = await fbApiRequest(`${AD_ACCOUNT_ID}/campaigns`, 'POST', campaignParams);
  console.log('\nCampaign result:', JSON.stringify(campaign, null, 2));

  if (campaign.id) {
    console.log('\n=== Testing Ad Set Creation ===');

    const adSetParams = {
      name: 'Test Lead Ad Set',
      campaign_id: campaign.id,
      daily_budget: '500',
      billing_event: 'IMPRESSIONS',
      optimization_goal: 'LEAD_GENERATION',
      bid_strategy: 'LOWEST_COST_WITHOUT_CAP',
      targeting: JSON.stringify({
        geo_locations: { countries: ['US'] },
        age_min: 25,
        age_max: 55
      }),
      status: 'PAUSED',
      promoted_object: JSON.stringify({ page_id: PAGE_ID })
    };

    const adSet = await fbApiRequest(`${AD_ACCOUNT_ID}/adsets`, 'POST', adSetParams);
    console.log('\nAd Set result:', JSON.stringify(adSet, null, 2));
  }

  console.log('\n=== Testing Lead Form Creation ===');

  const formParams = {
    name: 'Test Lead Form',
    questions: JSON.stringify([
      { type: 'FULL_NAME' },
      { type: 'EMAIL' },
      { type: 'PHONE' }
    ]),
    privacy_policy: JSON.stringify({ url: 'https://advancedmarketing.co/privacy' })
  };

  const form = await fbApiRequest(`${PAGE_ID}/leadgen_forms`, 'POST', formParams);
  console.log('\nLead Form result:', JSON.stringify(form, null, 2));
}

test().catch(console.error);
