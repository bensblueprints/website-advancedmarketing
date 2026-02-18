const https = require('https');

const ACCESS_TOKEN = 'EAAKJuvYZBJbgBQpCZAdughfZC4VrLQaozR8eJIQ0EW6TJ4gyXgUDeGrbzPET8mhFalgA8SuYSxdvYj9wFMY7QZBinRJbY11U1GMX06ZBsK1pz8YVAzjFd3eAtZCHmmLdZClMgZA0cZBnlRZAW7LYItiRyCuZCdJXnS2fEeEpGWBYtGZCPschTcBKAwNqe6zJsnnK79SZAyjZBt8PlVFEYO65ZBMxZAmAPDBj3TSq1ETYykc8pSGZBmjjfkrA2rWKWJ5uNXOfOOp7RXY4FMiuUNAAKwcq6niOPXAbHm9L4taxXmWKMnA9cMZCbm498RkO4zv2z6tnHQ0oMZD';
const AD_ACCOUNT_ID = 'act_2270551216699904';
const PAGE_ID = '936545672876282';

// Test with one campaign
const testCampaign = {
  name: 'Accountant',
  campaignId: '120238804640270430',
  age_min: 28,
  age_max: 60
};

async function testAdSet() {
  const targeting = {
    geo_locations: { countries: ['US'] },
    age_min: testCampaign.age_min,
    age_max: testCampaign.age_max,
    publisher_platforms: ['facebook', 'instagram'],
    facebook_positions: ['feed'],
    instagram_positions: ['stream']
  };

  const params = {
    access_token: ACCESS_TOKEN,
    name: `${testCampaign.name} - Lead Gen`,
    campaign_id: testCampaign.campaignId,
    billing_event: 'IMPRESSIONS',
    optimization_goal: 'LEAD_GENERATION',
    daily_budget: '500',
    bid_strategy: 'LOWEST_COST_WITHOUT_CAP',
    status: 'PAUSED',
    targeting: JSON.stringify(targeting),
    promoted_object: JSON.stringify({ page_id: PAGE_ID })
  };

  const postData = new URLSearchParams(params).toString();

  return new Promise((resolve, reject) => {
    const options = {
      hostname: 'graph.facebook.com',
      path: `/v24.0/${AD_ACCOUNT_ID}/adsets`,
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
        'Content-Length': Buffer.byteLength(postData)
      }
    };

    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        console.log('Status:', res.statusCode);
        console.log('Full Response:', data);
        try {
          const parsed = JSON.parse(data);
          console.log('\nParsed:', JSON.stringify(parsed, null, 2));
        } catch(e) {}
      });
    });
    req.on('error', console.error);
    req.write(postData);
    req.end();
  });
}

testAdSet();
