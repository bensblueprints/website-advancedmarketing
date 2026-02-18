// Facebook Lead Webhook Handler - Forwards leads to GoHighLevel with Pipeline Integration
const https = require('https');

// Configuration
const VERIFY_TOKEN = 'advancedmarketing_leads_2024';
const FB_ACCESS_TOKEN = process.env.FB_ACCESS_TOKEN || 'EAAKJuvYZBJbgBQtY59auKkBZBGR93hZA4VdSr8enUl84o2ZBZAC2axw5wu7woYRH7GF19jzQb2wEjkpHkh9YbLxDbcQsmYcPqke4za1J23OCas8h1nZApiQN1DybaGHvfQZCeWR3RRvEGCrzRjtIp4swZBuJEGEecY2r1ZA5a7V88ZCoMMzkZBjdwueJorUXHGZBGOkptZB6dAT0gsZCLOiZAkukvsxJGzRPUiS1AuZAh55XzEkZD';
const GHL_API_KEY = process.env.GHL_API_KEY || 'pit-c5f1dcfb-969d-49eb-924c-144e4695bc0a';
const GHL_LOCATION_ID = process.env.GHL_LOCATION_ID || 'fl5rL3eZQWBq2GYlDPkl';

// Industry to Pipeline Mapping (from GHL)
const pipelineMapping = {
  'Accountant': {
    pipelineId: 'hhPOKedfwMo7EIgs6Scg',
    stageId: 'a675b709-2449-4a84-860f-580b5c197c68', // New Lead
    tag: 'accountant-lead',
    source: 'Facebook - Accountant'
  },
  'Aesthetician': {
    pipelineId: 'xGVc9ObuuB3MMLKbJiw4',
    stageId: 'fad52675-8963-45c1-92e7-464a4540a9dd', // New Lead
    tag: 'aesthetician-lead',
    source: 'Facebook - Aesthetician'
  },
  'Auto Repair': {
    pipelineId: '6SnqepymUAWehrpBlmSo',
    stageId: 'dffa5b40-81a9-43eb-9100-fda15e8cfcef', // New Lead
    tag: 'auto-repair-lead',
    source: 'Facebook - Auto Repair'
  },
  'Chiropractor': {
    pipelineId: 'xpZpcbaAYy4VA4xrlQKS',
    stageId: 'cc448357-2d32-45f8-a2cb-2408a69b0e87', // New Lead
    tag: 'chiropractor-lead',
    source: 'Facebook - Chiropractor'
  },
  'Dentist': {
    pipelineId: 'JcIXbeY7xx8z51dxWzm7',
    stageId: 'cebb1dfa-f782-4fec-b299-5f978b61f47a', // New Lead
    tag: 'dentist-lead',
    source: 'Facebook - Dentist'
  },
  'Doctor': {
    pipelineId: 'E0rLE1x5wk1nDk7lNYvz',
    stageId: '55124905-ea7a-46ba-9eab-24492d8ac267', // New Lead
    tag: 'doctor-lead',
    source: 'Facebook - Doctor'
  },
  'Financial Advisor': {
    pipelineId: '9AsX4xmK9kTTLaTeQz3F',
    stageId: '748edf7e-c9fc-45c9-b16d-a7923eec1abc', // New Lead
    tag: 'financial-advisor-lead',
    source: 'Facebook - Financial Advisor'
  },
  'HVAC': {
    pipelineId: 'HYNIswl125zwUTA3R88J',
    stageId: '72e95dc3-f71d-4a69-a700-707f268345ad', // New Lead
    tag: 'hvac-lead',
    source: 'Facebook - HVAC'
  },
  'Lawyer': {
    pipelineId: 'gZ2G8g4z2vovDeqq4CeV',
    stageId: 'c5f2292a-73c5-47f7-b49b-f8b0eaa08337', // New Lead
    tag: 'lawyer-lead',
    source: 'Facebook - Lawyer'
  },
  'Personal Trainer': {
    pipelineId: 'w4iJDejms0nK6rtSmn4g',
    stageId: 'd3ad814b-5caa-4814-8c6b-cc8948ec0843', // New Lead
    tag: 'personal-trainer-lead',
    source: 'Facebook - Personal Trainer'
  },
  'Plumber': {
    pipelineId: '7b07AjnZNNBGyrSBQGaQ',
    stageId: '9d427f35-15c4-48c7-99b9-a6908520e2cc', // New Lead
    tag: 'plumber-lead',
    source: 'Facebook - Plumber'
  },
  'Real Estate': {
    pipelineId: 'hNDdysUAnqNEauWx1qKd',
    stageId: 'dedad54c-f661-4044-9d0b-89075cbf787a', // New Lead
    tag: 'real-estate-lead',
    source: 'Facebook - Real Estate'
  },
  'Restaurant': {
    pipelineId: 'I1zwdIzp6YtzzJPPb202',
    stageId: 'af1c8955-fc08-476a-a59f-412b321d8b8d', // New Lead
    tag: 'restaurant-lead',
    source: 'Facebook - Restaurant'
  },
  'Roofer': {
    pipelineId: '9Y81BHAdF4K1QXG26t1f',
    stageId: '73c54a5b-d0ed-4750-9b4b-851dea39df7d', // New Lead
    tag: 'roofer-lead',
    source: 'Facebook - Roofer'
  },
  'Wedding Photographer': {
    pipelineId: '7zcDJ9IihYCfjwu4noEG',
    stageId: 'ed9f34bd-3e73-48bd-af20-75f0d8fbfabb', // New Lead
    tag: 'wedding-photographer-lead',
    source: 'Facebook - Wedding Photographer'
  }
};

// Fetch lead details from Facebook
async function fetchLeadDetails(leadgenId) {
  return new Promise((resolve, reject) => {
    const options = {
      hostname: 'graph.facebook.com',
      path: `/v24.0/${leadgenId}?access_token=${FB_ACCESS_TOKEN}`,
      method: 'GET'
    };

    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(data));
        } catch (e) {
          reject(e);
        }
      });
    });
    req.on('error', reject);
    req.end();
  });
}

// Fetch form details to get the industry
async function fetchFormDetails(formId) {
  return new Promise((resolve, reject) => {
    const options = {
      hostname: 'graph.facebook.com',
      path: `/v24.0/${formId}?fields=name&access_token=${FB_ACCESS_TOKEN}`,
      method: 'GET'
    };

    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(data));
        } catch (e) {
          reject(e);
        }
      });
    });
    req.on('error', reject);
    req.end();
  });
}

// Make GHL API request
function ghlRequest(path, method, data) {
  return new Promise((resolve, reject) => {
    const postData = data ? JSON.stringify(data) : '';

    const options = {
      hostname: 'services.leadconnectorhq.com',
      path: path,
      method: method,
      headers: {
        'Authorization': `Bearer ${GHL_API_KEY}`,
        'Content-Type': 'application/json',
        'Version': '2021-07-28'
      }
    };

    if (postData) {
      options.headers['Content-Length'] = Buffer.byteLength(postData);
    }

    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          const result = JSON.parse(data);
          resolve(result);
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

// Create contact in GHL
async function createContact(leadData, industryInfo) {
  // Extract field values
  const fieldData = {};
  if (leadData.field_data) {
    leadData.field_data.forEach(field => {
      fieldData[field.name] = field.values[0];
    });
  }

  const nameParts = (fieldData.full_name || '').split(' ');
  const contact = {
    locationId: GHL_LOCATION_ID,
    firstName: nameParts[0] || '',
    lastName: nameParts.slice(1).join(' ') || '',
    email: fieldData.email || '',
    phone: fieldData.phone_number || '',
    companyName: fieldData.company_name || '',
    source: industryInfo.source,
    tags: [industryInfo.tag, 'facebook-lead', 'website-advancedmarketing']
  };

  console.log('Creating contact:', contact);
  return ghlRequest('/contacts/', 'POST', contact);
}

// Create opportunity in the pipeline
async function createOpportunity(contactId, industry, industryInfo, leadData) {
  const fieldData = {};
  if (leadData.field_data) {
    leadData.field_data.forEach(field => {
      fieldData[field.name] = field.values[0];
    });
  }

  const opportunity = {
    locationId: GHL_LOCATION_ID,
    pipelineId: industryInfo.pipelineId,
    pipelineStageId: industryInfo.stageId,
    contactId: contactId,
    name: `${fieldData.full_name || 'New Lead'} - ${industry}`,
    status: 'open',
    source: industryInfo.source
  };

  console.log('Creating opportunity:', opportunity);
  return ghlRequest('/opportunities/', 'POST', opportunity);
}

// Main handler
exports.handler = async (event, context) => {
  const { httpMethod, queryStringParameters, body } = event;

  // Handle verification request from Facebook
  if (httpMethod === 'GET') {
    const mode = queryStringParameters['hub.mode'];
    const token = queryStringParameters['hub.verify_token'];
    const challenge = queryStringParameters['hub.challenge'];

    if (mode === 'subscribe' && token === VERIFY_TOKEN) {
      console.log('Webhook verified successfully');
      return {
        statusCode: 200,
        body: challenge
      };
    }
    return {
      statusCode: 403,
      body: 'Verification failed'
    };
  }

  // Handle lead events
  if (httpMethod === 'POST') {
    try {
      const payload = JSON.parse(body);
      console.log('Received webhook:', JSON.stringify(payload, null, 2));

      if (payload.object === 'page') {
        for (const entry of payload.entry) {
          if (entry.changes) {
            for (const change of entry.changes) {
              if (change.field === 'leadgen') {
                const leadgenId = change.value.leadgen_id;
                const formId = change.value.form_id;

                console.log(`Processing lead: ${leadgenId} from form: ${formId}`);

                // Fetch full lead details
                const leadDetails = await fetchLeadDetails(leadgenId);
                console.log('Lead details:', JSON.stringify(leadDetails, null, 2));

                // Fetch form name to determine industry
                const formDetails = await fetchFormDetails(formId);
                const formName = formDetails.name || '';

                // Extract industry from form name (e.g., "Accountant - Website Lead Form")
                const industry = formName.split(' - ')[0];
                console.log(`Industry detected: ${industry}`);

                // Get pipeline info for this industry
                const industryInfo = pipelineMapping[industry] || {
                  pipelineId: 'jyp7iKBaKmA5clT40ZLF', // Default to Marketing Pipeline
                  stageId: 'cec60e4e-b6d7-4788-9e32-e1c73f536145', // New Lead
                  tag: 'facebook-lead',
                  source: 'Facebook Lead'
                };

                // Step 1: Create contact in GHL
                const contactResult = await createContact(leadDetails, industryInfo);
                console.log('Contact created:', contactResult);

                if (contactResult.contact && contactResult.contact.id) {
                  // Step 2: Create opportunity in the appropriate pipeline
                  const opportunityResult = await createOpportunity(
                    contactResult.contact.id,
                    industry,
                    industryInfo,
                    leadDetails
                  );
                  console.log('Opportunity created:', opportunityResult);
                }
              }
            }
          }
        }
      }

      return {
        statusCode: 200,
        body: JSON.stringify({ status: 'ok' })
      };
    } catch (error) {
      console.error('Error processing webhook:', error);
      return {
        statusCode: 500,
        body: JSON.stringify({ error: error.message })
      };
    }
  }

  return {
    statusCode: 405,
    body: 'Method not allowed'
  };
};
