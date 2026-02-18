const https = require('https');

const ACCESS_TOKEN = 'EAAKJuvYZBJbgBQpCZAdughfZC4VrLQaozR8eJIQ0EW6TJ4gyXgUDeGrbzPET8mhFalgA8SuYSxdvYj9wFMY7QZBinRJbY11U1GMX06ZBsK1pz8YVAzjFd3eAtZCHmmLdZClMgZA0cZBnlRZAW7LYItiRyCuZCdJXnS2fEeEpGWBYtGZCPschTcBKAwNqe6zJsnnK79SZAyjZBt8PlVFEYO65ZBMxZAmAPDBj3TSq1ETYykc8pSGZBmjjfkrA2rWKWJ5uNXOfOOp7RXY4FMiuUNAAKwcq6niOPXAbHm9L4taxXmWKMnA9cMZCbm498RkO4zv2z6tnHQ0oMZD';
const AD_ACCOUNT_ID = 'act_2270551216699904';
const PAGE_ID = '936545672876282';

const testCampaign = {
  name: 'Accountant',
  formId: '880166834623159',
  slug: 'accountant',
  headline: 'Grow Your Accounting Practice',
  primaryText: '📊 Tired of chasing clients? Get a website that brings them to you. Professional accounting websites that convert visitors into booked appointments.',
  description: 'Custom websites for accountants & CPAs'
};

async function testCreative() {
  const objectStorySpec = {
    page_id: PAGE_ID,
    link_data: {
      call_to_action: {
        type: 'LEARN_MORE',
        value: { lead_gen_form_id: testCampaign.formId }
      },
      description: testCampaign.description,
      link: `https://website.advancedmarketing.co/${testCampaign.slug}/`,
      message: testCampaign.primaryText,
      name: testCampaign.headline
    }
  };

  const params = {
    access_token: ACCESS_TOKEN,
    name: `${testCampaign.name} - Creative`,
    object_story_spec: JSON.stringify(objectStorySpec)
  };

  const postData = new URLSearchParams(params).toString();

  return new Promise((resolve, reject) => {
    const options = {
      hostname: 'graph.facebook.com',
      path: `/v24.0/${AD_ACCOUNT_ID}/adcreatives`,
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

testCreative();
