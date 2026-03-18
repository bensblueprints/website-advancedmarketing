const fs = require('fs');
const path = require('path');

const baseDir = path.join(process.env.USERPROFILE, 'Desktop', 'Github Repo Backup 2-18-2026', 'advancedmarketing', 'website');
const allPages = ['accountant','aesthetician','auto-repair','chiropractor','dentist','doctor','financial-advisor','hvac','lawyer','personal-trainer','plumber','real-estate','restaurant','roofer','wedding-photographer','ads','blog','examples','team'];

const floatingCSS = `
        /* Floating Call Widget */
        .floating-call-btn {
            position: fixed; bottom: 28px; right: 28px; z-index: 9999;
            width: 64px; height: 64px; border-radius: 50%;
            background: linear-gradient(135deg, #6366f1, #4f46e5);
            border: none; cursor: pointer; display: flex; align-items: center; justify-content: center;
            box-shadow: 0 4px 20px rgba(99,102,241,0.4), 0 0 40px rgba(99,102,241,0.15);
            transition: all 0.3s ease; animation: floatPulse 3s ease-in-out infinite;
        }
        .floating-call-btn:hover {
            transform: scale(1.1); box-shadow: 0 6px 30px rgba(99,102,241,0.6), 0 0 60px rgba(99,102,241,0.25);
        }
        .floating-call-btn svg { width: 28px; height: 28px; fill: #fff; }
        .floating-call-label {
            position: fixed; bottom: 36px; right: 100px; z-index: 9999;
            background: #1a1a2e; border: 1px solid rgba(255,255,255,0.1); border-radius: 10px;
            padding: 8px 14px; color: #fff; font-family: inherit;
            font-size: 0.8rem; font-weight: 500; white-space: nowrap;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3); pointer-events: none;
            opacity: 0; transform: translateX(10px); transition: all 0.3s ease;
        }
        .floating-call-btn:hover + .floating-call-label,
        .floating-call-label.show { opacity: 1; transform: translateX(0); }
        .floating-call-label::after {
            content: ''; position: absolute; right: -6px; top: 50%; transform: translateY(-50%);
            border: 6px solid transparent; border-left-color: #1a1a2e;
        }
        @keyframes floatPulse {
            0%, 100% { box-shadow: 0 4px 20px rgba(99,102,241,0.4), 0 0 40px rgba(99,102,241,0.15); }
            50% { box-shadow: 0 4px 25px rgba(99,102,241,0.55), 0 0 50px rgba(99,102,241,0.25); }
        }
        @media (max-width: 768px) {
            .floating-call-btn { width: 56px; height: 56px; bottom: 20px; right: 20px; }
            .floating-call-btn svg { width: 24px; height: 24px; }
            .floating-call-label { display: none; }
        }`;

const floatingHTML = `
    <!-- Floating Call Widget -->
    <button class="floating-call-btn" onclick="openVoiceChat('agent_0901khqt9q1jfazs86en39aeb0nr', 'Talk to Our AI Assistant', 'Ask about our services, pricing, or book a strategy call')" aria-label="Talk to AI Assistant">
        <svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M20.01 15.38c-1.23 0-2.42-.2-3.53-.56a.977.977 0 0 0-1.01.24l-1.57 1.97c-2.83-1.35-5.48-3.9-6.89-6.83l1.95-1.66c.27-.28.35-.67.24-1.02-.37-1.11-.56-2.3-.56-3.53 0-.54-.45-.99-.99-.99H4.19C3.65 3 3 3.24 3 3.99 3 13.28 10.73 21 20.01 21c.71 0 .99-.63.99-1.18v-3.45c0-.54-.45-.99-.99-.99z"/></svg>
    </button>
    <div class="floating-call-label show">Talk to AI 24/7</div>
    <script>
    setTimeout(function() {
        var label = document.querySelector('.floating-call-label');
        if (label) label.classList.remove('show');
    }, 5000);
    </script>`;

let updated = 0, skipped = 0;

for (const page of allPages) {
    const filePath = path.join(baseDir, page, 'index.html');
    if (!fs.existsSync(filePath)) {
        console.log('SKIP (no file): ' + page);
        skipped++;
        continue;
    }

    let html = fs.readFileSync(filePath, 'utf8');

    if (html.includes('floating-call-btn')) {
        console.log('SKIP (already has): ' + page);
        skipped++;
        continue;
    }

    // Inject CSS before last </style>
    const styleIdx = html.lastIndexOf('</style>');
    if (styleIdx === -1) { console.log('SKIP (no style): ' + page); skipped++; continue; }
    html = html.slice(0, styleIdx) + floatingCSS + '\n    ' + html.slice(styleIdx);

    // Inject HTML before voice modal or </body>
    if (html.includes('<!-- Voice Agent Modal -->')) {
        html = html.replace('<!-- Voice Agent Modal -->', floatingHTML + '\n\n    <!-- Voice Agent Modal -->');
    } else if (html.includes('<!-- Voice Modal -->')) {
        html = html.replace('<!-- Voice Modal -->', floatingHTML + '\n\n    <!-- Voice Modal -->');
    } else {
        html = html.replace('</body>', floatingHTML + '\n</body>');
    }

    fs.writeFileSync(filePath, html, 'utf8');
    console.log('UPDATED: ' + page);
    updated++;
}

console.log('\nDone: ' + updated + ' pages updated, ' + skipped + ' skipped');
