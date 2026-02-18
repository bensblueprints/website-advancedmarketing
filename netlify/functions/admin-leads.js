const { neon } = require('@neondatabase/serverless');

const sql = neon(process.env.DATABASE_URL);

// Simple admin authentication
const ADMIN_USERNAME = process.env.ADMIN_USERNAME || 'admin';
const ADMIN_PASSWORD = process.env.ADMIN_PASSWORD || 'AdvancedMarketing2024!';

function verifyAuth(event) {
  const authHeader = event.headers.authorization || '';

  if (!authHeader.startsWith('Basic ')) {
    return false;
  }

  const base64Credentials = authHeader.slice(6);
  const credentials = Buffer.from(base64Credentials, 'base64').toString('utf8');
  const [username, password] = credentials.split(':');

  return username === ADMIN_USERNAME && password === ADMIN_PASSWORD;
}

exports.handler = async (event, context) => {
  // CORS headers
  const headers = {
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Headers': 'Content-Type, Authorization',
    'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS',
    'Content-Type': 'application/json'
  };

  // Handle preflight
  if (event.httpMethod === 'OPTIONS') {
    return { statusCode: 200, headers, body: '' };
  }

  // Verify authentication
  if (!verifyAuth(event)) {
    return {
      statusCode: 401,
      headers: { ...headers, 'WWW-Authenticate': 'Basic realm="Admin Area"' },
      body: JSON.stringify({ error: 'Unauthorized' })
    };
  }

  try {
    const path = event.path.replace('/.netlify/functions/admin-leads', '');
    const method = event.httpMethod;

    // GET /admin-leads - List all leads
    if (method === 'GET' && (!path || path === '/')) {
      const params = event.queryStringParameters || {};
      const industry = params.industry;
      const status = params.status;
      const limit = parseInt(params.limit) || 100;
      const offset = parseInt(params.offset) || 0;

      // Build query based on filters
      let leads;
      let countResult;

      if (industry && status) {
        leads = await sql`SELECT * FROM leads WHERE industry = ${industry} AND payment_status = ${status} ORDER BY created_at DESC LIMIT ${limit} OFFSET ${offset}`;
        countResult = await sql`SELECT COUNT(*) as total FROM leads WHERE industry = ${industry} AND payment_status = ${status}`;
      } else if (industry) {
        leads = await sql`SELECT * FROM leads WHERE industry = ${industry} ORDER BY created_at DESC LIMIT ${limit} OFFSET ${offset}`;
        countResult = await sql`SELECT COUNT(*) as total FROM leads WHERE industry = ${industry}`;
      } else if (status) {
        leads = await sql`SELECT * FROM leads WHERE payment_status = ${status} ORDER BY created_at DESC LIMIT ${limit} OFFSET ${offset}`;
        countResult = await sql`SELECT COUNT(*) as total FROM leads WHERE payment_status = ${status}`;
      } else {
        leads = await sql`SELECT * FROM leads ORDER BY created_at DESC LIMIT ${limit} OFFSET ${offset}`;
        countResult = await sql`SELECT COUNT(*) as total FROM leads`;
      }

      const total = parseInt(countResult[0].total);

      // Get stats
      const stats = await sql`
        SELECT
          COUNT(*) as total_leads,
          COUNT(CASE WHEN payment_status = 'paid' THEN 1 END) as paid_leads,
          COUNT(CASE WHEN payment_status = 'pending' THEN 1 END) as pending_leads,
          COUNT(CASE WHEN created_at > NOW() - INTERVAL '24 hours' THEN 1 END) as last_24h,
          COUNT(CASE WHEN created_at > NOW() - INTERVAL '7 days' THEN 1 END) as last_7d
        FROM leads
      `;

      // Get industry breakdown
      const industryStats = await sql`
        SELECT industry, COUNT(*) as count
        FROM leads
        GROUP BY industry
        ORDER BY count DESC
      `;

      return {
        statusCode: 200,
        headers,
        body: JSON.stringify({
          success: true,
          leads,
          pagination: { total, limit, offset },
          stats: stats[0],
          industryBreakdown: industryStats
        })
      };
    }

    // GET /admin-leads/:id - Get single lead
    if (method === 'GET' && path.match(/^\/\d+$/)) {
      const id = path.slice(1);
      const lead = await sql`SELECT * FROM leads WHERE id = ${id}`;

      if (lead.length === 0) {
        return {
          statusCode: 404,
          headers,
          body: JSON.stringify({ error: 'Lead not found' })
        };
      }

      return {
        statusCode: 200,
        headers,
        body: JSON.stringify({ success: true, lead: lead[0] })
      };
    }

    // PUT /admin-leads/:id - Update lead
    if (method === 'PUT' && path.match(/^\/\d+$/)) {
      const id = path.slice(1);
      const data = JSON.parse(event.body);

      const updated = await sql`
        UPDATE leads
        SET
          payment_status = COALESCE(${data.payment_status}, payment_status),
          name = COALESCE(${data.name}, name),
          email = COALESCE(${data.email}, email),
          phone = COALESCE(${data.phone}, phone),
          company = COALESCE(${data.company}, company),
          industry = COALESCE(${data.industry}, industry),
          budget = COALESCE(${data.budget}, budget),
          project_details = COALESCE(${data.project_details}, project_details)
        WHERE id = ${id}
        RETURNING *
      `;

      return {
        statusCode: 200,
        headers,
        body: JSON.stringify({ success: true, lead: updated[0] })
      };
    }

    // DELETE /admin-leads/:id - Delete lead
    if (method === 'DELETE' && path.match(/^\/\d+$/)) {
      const id = path.slice(1);
      await sql`DELETE FROM leads WHERE id = ${id}`;

      return {
        statusCode: 200,
        headers,
        body: JSON.stringify({ success: true, message: 'Lead deleted' })
      };
    }

    // GET /admin-leads/export - Export leads as CSV
    if (method === 'GET' && path === '/export') {
      const leads = await sql`SELECT * FROM leads ORDER BY created_at DESC`;

      const csvHeaders = ['ID', 'Name', 'Company', 'Email', 'Phone', 'Industry', 'Budget', 'Project Details', 'Payment Status', 'Created At'];
      const csvRows = leads.map(lead => [
        lead.id,
        `"${(lead.name || '').replace(/"/g, '""')}"`,
        `"${(lead.company || '').replace(/"/g, '""')}"`,
        lead.email,
        lead.phone,
        lead.industry,
        lead.budget,
        `"${(lead.project_details || '').replace(/"/g, '""')}"`,
        lead.payment_status,
        lead.created_at
      ].join(','));

      const csv = [csvHeaders.join(','), ...csvRows].join('\n');

      return {
        statusCode: 200,
        headers: {
          ...headers,
          'Content-Type': 'text/csv',
          'Content-Disposition': `attachment; filename="leads-${new Date().toISOString().split('T')[0]}.csv"`
        },
        body: csv
      };
    }

    return {
      statusCode: 404,
      headers,
      body: JSON.stringify({ error: 'Not found' })
    };

  } catch (error) {
    console.error('Admin API Error:', error);
    return {
      statusCode: 500,
      headers,
      body: JSON.stringify({ error: 'Internal server error', details: error.message })
    };
  }
};
