# website.advancedmarketing.co

## Overview
- **Subdomain:** website.advancedmarketing.co
- **Netlify Site:** web-design-pages-am (ID: 20a564f4-ab83-432f-a548-ce127ba56d84)
- **GitHub Repo:** NEEDS CREATION → bensblueprints/website-advancedmarketing
- **Type:** Static site — 15 industry landing pages + examples + blogs + ads
- **Parent folder:** C:\Users\admin\Desktop\Github Repo Backup 2-18-2026\advancedmarketing\website\

## Credentials
See master credentials: `C:\Users\admin\.claude\projects\C--Users-admin-Desktop-Founders-Vietnam\memory\credentials.md`
- Netlify token: nfp_qdr1zz7uAYjWSMSU2LBySaVW1nhF4U9T6ec9
- Cloudflare token: UtW2SjqpYV9pn7moY-DhhyGFeOecpKfhstGeoKBb
- ElevenLabs API: sk_748454d1dce0403d4513bf8c34fc05f7453c6291e0be522e
- ClickUp token: pk_306728756_PAMBIWTJU040ZANKZR4H1ZWCEOS2GUSC
- gh CLI: export PATH="$PATH:/c/Program Files/GitHub CLI"
- Node.js: export PATH="$PATH:/c/Program Files/nodejs"

## Deployment
- Currently: Manual deploy to Netlify API (POST /deploys with file hashes, PUT each file)
- TODO: Create GitHub repo, push files, link to Netlify for auto-deploy + rollback
- DNS: Cloudflare zone 336d95bd4610e03e5ad636bbe98fe786, A record → 75.2.60.5

## Site Structure (200 files)
- `/index.html` — main homepage (116KB)
- `/roofer/index.html`, `/lawyer/index.html`, etc. — 15 industry landing pages
- `/examples/roofer/index.html`, etc. — 15 example/portfolio preview pages
- `/blog/{industry}/` — 3 blog posts per industry (45 total)
- `/screenshots/` — 15 industry screenshot PNGs
- `/ads/` — 60+ ad creative PNGs
- `/admin/index.html` — admin page
- `/netlify/functions/` — serverless functions (submit-lead, facebook-leads, admin-leads)
- `/assets/logo.png`, `/app_icon.png` — branding

## Industry Pages HTML Structure
Each industry page (e.g. `/roofer/index.html`) has:
- Facebook Pixel tracking
- Fixed nav with logo, "Service Industries" dropdown (15 links), CTA button
- Hero section with headline, stats, 2 CTA buttons, browser mockup screenshot
- Pain points section (4 cards)
- Solution section (4 features + 4 stats)
- Pricing section ($1,000 setup + $297/month)
- Final CTA section
- Blog/resources (3 articles)
- Footer
- Each page uses unique accent color (roofer=orange, lawyer=navy, etc.)
- Font: Bebas Neue + Barlow (Google Fonts)

---

# CURRENT TASK: Add Voice Demo Buttons to Industry Pages

## What Needs To Happen
Add TWO ElevenLabs voice buttons to each of the 15 industry landing pages:

### Button 1: "Listen To Demo" (receptionist demo)
Shows visitors what an AI receptionist sounds like for their industry.
Opens a voice chat modal with the ElevenLabs Conversational AI widget.

### Button 2: "Talk To Our Sales Team" (sales closer)
After hearing the demo, pitches AM's services specific to their industry.
Pushes to book a call with Ben Boyce.

## Where To Place Buttons
- **Hero section** — add as additional CTAs alongside the existing 2 buttons
- **Solution section** — near the "24/7 Call Answering" feature
- **Pricing section** — before the buy button as a low-friction alternative

## Implementation
1. Add `<script src="https://elevenlabs.io/convai-widget/index.js" async></script>` before `</body>`
2. Add voice modal overlay HTML (same pattern as team.advancedmarketing.co)
3. Add JS function `openVoiceChat(agentId, name, title)`
4. Add styled buttons to hero section
5. Style modal to match each page's color theme

## Agent IDs Per Industry
| Slug | Demo Receptionist ID | Sales Closer ID |
|------|---------------------|-----------------|
| roofer | agent_7701khqc7xfreayvvwh5362g9kek | agent_8401khqehw77f41ae3c4e9wa1nz3 |
| lawyer | agent_7401khqc7yxgf3qsqb204fnhdfd3 | agent_1501khqehxpmfqct5d7ecjn3tjg4 |
| doctor | agent_3701khqc80baf96v8sewx6pgtw73 | agent_2901khqehz5kfj1r32nf41nbhj4p |
| aesthetician | agent_2001khqc8205fycve7a9j4f8xe30 | agent_9401khqej0n9fhnsk7xz8qf864hm |
| accountant | agent_2301khqc83dmee0vgfw19cp89txd | agent_4001khqej243fp9sq6b7514e17rr |
| dentist | agent_6901khqc84vkf919xy9tgbp5w2z7 | agent_8101khqej3g7ehqt6hvbvqce6gw9 |
| real-estate | agent_1001khqc869wexxr0r8wmjw6t1ae | agent_5501khqej4x9ekptwftq16zfdn86 |
| plumber | agent_2301khqc87pre5xrfg0kf7y8gvgd | agent_9101khqejac9f8w91peq0hpw9qe2 |
| hvac | agent_6301khqc899xfmw8cc7vb7fwkpdn | agent_8201khqejbzjejqbqvjhqpqfjwd3 |
| personal-trainer | agent_4101khqc8apefvcsaerw3m2pyf9p | agent_9601khqejdbtfy8swgnq57n31fc6 |
| restaurant | agent_2801khqc8cjjfgp8r59pgdqjfp07 | agent_5201khqejepqfwgbp5crtt5jqygn |
| wedding-photographer | agent_8701khqc8dyxebgv1sgtps4bzvxw | agent_2301khqejg55f80affm5w0ytxp9f |
| auto-repair | agent_0901khqc8fdfev49n6myfgapnvn0 | agent_2701khqejhv3eqwra4f6vrpjg2de |
| chiropractor | agent_4101khqc8gx6fx08548rf3znj9y3 | agent_8201khqejkwxf5y99crxej6xg7q9 |
| financial-advisor | agent_3301khqc8jbje09rpty38fp6gtbc | agent_9501khqejnbafbbrfm72d50tmr77 |

## After Adding Buttons
1. Create GitHub repo: `gh repo create bensblueprints/website-advancedmarketing --public --source .`
2. Push all files to repo
3. Link Netlify to repo OR do manual deploy via API
4. Verify all 15 pages load correctly on website.advancedmarketing.co
5. Test voice buttons work on each page

## ClickUp Tasks (already created)
- 86ewn14j2: Create GitHub repo for website.advancedmarketing.co
- 86ewn14j9: Create 15 ElevenLabs sales closer agents — DONE
- 86ewn14jf: Add Listen To Demo + sales closer buttons to 15 industry pages — IN PROGRESS
- 86ewn14jk: Set up GoHighLevel integration (deferred — no API key)
- 86ewn14ju: Build n8n workflow for voice lead automation
- 86ewn14k0: Fix advancedmarketing.co root domain DNS

## GoHighLevel Integration (LIVE)
- **GHL API Key:** pit-c30f5d43-c6a6-4003-b61a-301dd8109d10
- **Location ID:** UBmPAwAYktetwRC3MC0Z
- **Pipeline:** Local Leads Marketing (ID: WvKfOYShxBDIMYpAs9un)
- **New Lead Stage:** 88d86bfe-25fc-457e-bb94-098867ff4519
- **Contacted Stage:** 77eb7203-00d1-4068-bd9e-665f42956535
- **Proposal Sent Stage:** da52dde9-de1d-498f-b9bf-90790c693985
- **Closed Stage:** feee409e-977d-4c93-bb9d-9eb637f1a04e

### How It Works
1. User talks to any voice agent (31 total: 30 industry + 1 AM sales)
2. ElevenLabs fires post-call webhook to Netlify function
3. Webhook extracts name, email, phone, business type, goals from conversation
4. Creates contact in GHL + opportunity in "Local Leads Marketing" pipeline at "New Lead" stage
5. Data collection fields configured on all agents: name, email, phone, business_type, goals, business_name

### Webhook Details
- **Webhook ID:** c41cfbbd8bfa4370a82ab9ac37d70259
- **Webhook Secret:** wsec_7cb9026cc39d02479713011c8dd67e0da5ea3b13f082cbbb6e07f9c6b3919a02
- **Endpoints:**
  - advancedmarketing.co/.netlify/functions/elevenlabs-webhook
  - website.advancedmarketing.co/.netlify/functions/elevenlabs-webhook

## Calendar Booking Integration (LIVE)
- **Calendar ID:** p6LcssokpBTsKfh07bzu
- **Schedule:** Mon-Fri 8:00 AM - 5:00 PM (Bangkok time, +07:00)
- **Slot Duration:** 30 minutes
- **Team Member (assigned):** ZHEyBHu6sgN8ruE5v7KU (Benjamin)
- **ElevenLabs check_slots tool:** tool_8101khqx79f0fj6sx89hfa09t1ej
- **ElevenLabs book_appointment tool:** tool_8701khqzsq9ke0ks09z0pp4xpceg
- **AM Sales Agent ID:** agent_0901khqt9q1jfazs86en39aeb0nr

### How Calendar Booking Works
1. Voice agent collects caller's name, email, phone, business type, goals
2. Agent calls check_slots tool → Netlify function → GHL free-slots API → returns available times
3. Agent presents times to caller, caller picks one
4. Agent calls book_appointment tool → Netlify function → GHL:
   - Creates/upserts contact
   - Books 30-min appointment on Benjamin's calendar
   - Creates opportunity in pipeline (New Lead stage)
5. Post-call webhook fires → appends full transcript to contact notes

### Netlify Functions
- `check-slots.js` — GET endpoint, queries GHL calendar for next 7 days of free slots
- `book-appointment.js` — POST endpoint, creates contact + appointment + opportunity
- `elevenlabs-webhook.js` — POST endpoint, creates contact + opportunity + appends transcript

## Workflow Rules (from Ben)
- CREATE ClickUp tasks BEFORE starting work, mark complete when done
- ALWAYS post to ClickUp progress channel (view ID: 7-90182459032-8)
- ALWAYS push to GitHub, then deploy, then verify changes are live
- After every change: push → deploy → check the live URL
- Save error fixes to memory across all project folders
- NEVER ask to confirm, just do the work (AI Autonomy Rule)
