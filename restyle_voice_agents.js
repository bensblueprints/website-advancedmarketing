#!/usr/bin/env node
/**
 * Restyle voice agent buttons on all 15 industry pages.
 * Strips old voice CSS/buttons/modal and re-injects with polished styling.
 */

const fs = require('fs');
const path = require('path');

const SCRIPT_DIR = __dirname;

const AGENT_IDS = {
    "roofer":               ["agent_7701khqc7xfreayvvwh5362g9kek", "agent_8401khqehw77f41ae3c4e9wa1nz3"],
    "lawyer":               ["agent_7401khqc7yxgf3qsqb204fnhdfd3", "agent_1501khqehxpmfqct5d7ecjn3tjg4"],
    "doctor":               ["agent_3701khqc80baf96v8sewx6pgtw73", "agent_2901khqehz5kfj1r32nf41nbhj4p"],
    "aesthetician":         ["agent_2001khqc8205fycve7a9j4f8xe30", "agent_9401khqej0n9fhnsk7xz8qf864hm"],
    "accountant":           ["agent_2301khqc83dmee0vgfw19cp89txd", "agent_4001khqej243fp9sq6b7514e17rr"],
    "dentist":              ["agent_6901khqc84vkf919xy9tgbp5w2z7", "agent_8101khqej3g7ehqt6hvbvqce6gw9"],
    "real-estate":          ["agent_1001khqc869wexxr0r8wmjw6t1ae", "agent_5501khqej4x9ekptwftq16zfdn86"],
    "plumber":              ["agent_2301khqc87pre5xrfg0kf7y8gvgd", "agent_9101khqejac9f8w91peq0hpw9qe2"],
    "hvac":                 ["agent_6301khqc899xfmw8cc7vb7fwkpdn", "agent_8201khqejbzjejqbqvjhqpqfjwd3"],
    "personal-trainer":     ["agent_4101khqc8apefvcsaerw3m2pyf9p", "agent_9601khqejdbtfy8swgnq57n31fc6"],
    "restaurant":           ["agent_2801khqc8cjjfgp8r59pgdqjfp07", "agent_5201khqejepqfwgbp5crtt5jqygn"],
    "wedding-photographer": ["agent_8701khqc8dyxebgv1sgtps4bzvxw", "agent_2301khqejg55f80affm5w0ytxp9f"],
    "auto-repair":          ["agent_0901khqc8fdfev49n6myfgapnvn0", "agent_2701khqejhv3eqwra4f6vrpjg2de"],
    "chiropractor":         ["agent_4101khqc8gx6fx08548rf3znj9y3", "agent_8201khqejkwxf5y99crxej6xg7q9"],
    "financial-advisor":    ["agent_3301khqc8jbje09rpty38fp6gtbc", "agent_9501khqejnbafbbrfm72d50tmr77"],
};

const VOICE_CSS = `
        /* Voice Agent Buttons & Modal */
        .voice-ctas {
            display: flex;
            gap: 12px;
            margin-top: 16px;
            flex-wrap: wrap;
        }
        .btn-voice {
            display: inline-flex;
            align-items: center;
            gap: 10px;
            padding: 14px 24px;
            border-radius: 50px;
            font-weight: 700;
            font-size: 0.85rem;
            letter-spacing: 0.5px;
            text-transform: uppercase;
            cursor: pointer;
            text-decoration: none;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }
        .btn-voice-demo {
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.15), rgba(139, 92, 246, 0.15));
            border: 1px solid rgba(99, 102, 241, 0.4);
            color: #a5b4fc;
        }
        .btn-voice-demo:hover {
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.3), rgba(139, 92, 246, 0.3));
            border-color: rgba(99, 102, 241, 0.7);
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(99, 102, 241, 0.25);
        }
        .btn-voice-sales {
            background: linear-gradient(135deg, rgba(16, 185, 129, 0.15), rgba(52, 211, 153, 0.15));
            border: 1px solid rgba(16, 185, 129, 0.4);
            color: #6ee7b7;
        }
        .btn-voice-sales:hover {
            background: linear-gradient(135deg, rgba(16, 185, 129, 0.3), rgba(52, 211, 153, 0.3));
            border-color: rgba(16, 185, 129, 0.7);
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(16, 185, 129, 0.25);
        }
        .btn-voice .voice-icon {
            width: 18px;
            height: 18px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 12px;
            flex-shrink: 0;
        }
        .btn-voice-demo .voice-icon {
            background: rgba(99, 102, 241, 0.3);
        }
        .btn-voice-sales .voice-icon {
            background: rgba(16, 185, 129, 0.3);
        }
        .btn-voice .pulse-dot {
            width: 6px;
            height: 6px;
            border-radius: 50%;
            animation: voicePulse 2s ease-in-out infinite;
            flex-shrink: 0;
        }
        .btn-voice-demo .pulse-dot { background: #818cf8; }
        .btn-voice-sales .pulse-dot { background: #34d399; }
        @keyframes voicePulse {
            0%, 100% { opacity: 0.4; transform: scale(1); }
            50% { opacity: 1; transform: scale(1.5); }
        }
        .voice-modal-overlay {
            display: none;
            position: fixed;
            inset: 0;
            background: rgba(0, 0, 0, 0.9);
            z-index: 10000;
            justify-content: center;
            align-items: center;
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
        }
        .voice-modal-overlay.active {
            display: flex;
        }
        .voice-modal {
            background: linear-gradient(145deg, #1a1a2e 0%, #16162a 100%);
            border: 1px solid rgba(99, 102, 241, 0.2);
            border-radius: 20px;
            padding: 2.5rem 2rem;
            width: 90%;
            max-width: 480px;
            position: relative;
            box-shadow: 0 25px 80px rgba(0,0,0,0.6), 0 0 40px rgba(99, 102, 241, 0.1);
            text-align: center;
            animation: modalIn 0.3s ease-out;
        }
        @keyframes modalIn {
            from { opacity: 0; transform: scale(0.95) translateY(10px); }
            to { opacity: 1; transform: scale(1) translateY(0); }
        }
        .voice-modal-close {
            position: absolute;
            top: 16px;
            right: 20px;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.1);
            color: #fff;
            width: 36px;
            height: 36px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.25rem;
            cursor: pointer;
            transition: all 0.2s;
            z-index: 1;
        }
        .voice-modal-close:hover {
            background: rgba(255,255,255,0.1);
            border-color: rgba(255,255,255,0.2);
        }
        .voice-modal h3 {
            color: #fff;
            margin-bottom: 0.25rem;
            font-size: 1.35rem;
            font-weight: 700;
        }
        .voice-modal p {
            color: #8b8fa3;
            margin-bottom: 1.5rem;
            font-size: 0.9rem;
            line-height: 1.5;
        }
        .voice-modal elevenlabs-convai {
            display: block;
            margin: 0 auto;
        }
        @media (max-width: 768px) {
            .voice-ctas {
                flex-direction: column;
                gap: 10px;
            }
            .btn-voice {
                width: 100%;
                justify-content: center;
                padding: 12px 20px;
                font-size: 0.8rem;
            }
        }
`;

function makeButtonsHtml(demoId, salesId) {
    return `
                        <div class="voice-ctas">
                            <a href="javascript:void(0)" onclick="openVoiceChat('${demoId}', 'AI Receptionist Demo', 'Hear how an AI receptionist handles calls for your business')" class="btn-voice btn-voice-demo">
                                <span class="voice-icon">&#x1F3A7;</span>
                                Listen To Demo
                                <span class="pulse-dot"></span>
                            </a>
                            <a href="javascript:void(0)" onclick="openVoiceChat('${salesId}', 'Talk To Our Sales Team', 'Chat with our AI specialist about growing your business')" class="btn-voice btn-voice-sales">
                                <span class="voice-icon">&#x1F4DE;</span>
                                Talk To Sales
                                <span class="pulse-dot"></span>
                            </a>
                        </div>`;
}

const MODAL_HTML_JS = `
    <!-- Voice Agent Modal -->
    <div class="voice-modal-overlay" id="voiceModal">
        <div class="voice-modal">
            <button class="voice-modal-close" onclick="closeVoiceChat()">&times;</button>
            <h3 id="voiceModalTitle">AI Voice Demo</h3>
            <p id="voiceModalSubtitle">Click the microphone to start talking</p>
            <div id="voiceWidgetContainer"></div>
        </div>
    </div>

    <script>
    function openVoiceChat(agentId, title, subtitle) {
        document.getElementById('voiceModalTitle').textContent = title;
        document.getElementById('voiceModalSubtitle').textContent = subtitle;
        var container = document.getElementById('voiceWidgetContainer');
        container.innerHTML = '';
        var widget = document.createElement('elevenlabs-convai');
        widget.setAttribute('agent-id', agentId);
        container.appendChild(widget);
        document.getElementById('voiceModal').classList.add('active');
        document.body.style.overflow = 'hidden';
    }
    function closeVoiceChat() {
        document.getElementById('voiceModal').classList.remove('active');
        document.getElementById('voiceWidgetContainer').innerHTML = '';
        document.body.style.overflow = '';
    }
    document.getElementById('voiceModal').addEventListener('click', function(e) {
        if (e.target === this) closeVoiceChat();
    });
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape') closeVoiceChat();
    });
    </script>
    <script src="https://elevenlabs.io/convai-widget/index.js" async></script>
`;


function restylePage(industry) {
    const filepath = path.join(SCRIPT_DIR, industry, 'index.html');
    if (!fs.existsSync(filepath)) {
        console.log(`  SKIP (not found): ${industry}`);
        return false;
    }

    let content = fs.readFileSync(filepath, 'utf-8');

    if (!content.includes('openVoiceChat')) {
        console.log(`  SKIP (no voice agents): ${industry}`);
        return false;
    }

    const [demoId, salesId] = AGENT_IDS[industry];

    // 1. Remove old voice CSS block
    content = content.replace(/\n\s*\/\* Voice Agent Modal \*\/[\s\S]*?\.btn-voice:hover,\s*a\.btn-voice:hover\s*\{[^}]*\}\s*\n/g, '\n');

    // 2. Remove old voice buttons from hero-ctas
    // Remove the standalone btn-voice links (not wrapped in voice-ctas div)
    content = content.replace(/\n\s*<a href="javascript:void\(0\)" onclick="openVoiceChat\([^)]+\)" class="btn-voice">\s*[\s\S]*?<\/a>/g, '');

    // 3. Remove old modal + scripts
    content = content.replace(/\n\s*<!-- Voice Agent Modal -->[\s\S]*?<script src="https:\/\/elevenlabs\.io\/convai-widget\/index\.js" async><\/script>\s*/g, '\n');

    // 4. Inject new CSS before </style>
    const styleCloseIdx = content.indexOf('</style>');
    if (styleCloseIdx === -1) {
        console.log(`  ERROR (no </style>): ${industry}`);
        return false;
    }
    content = content.slice(0, styleCloseIdx) + VOICE_CSS + '\n    ' + content.slice(styleCloseIdx);

    // 5. Inject new buttons after hero-ctas closing </div>
    const buttonsHtml = makeButtonsHtml(demoId, salesId);
    const heroCTAPattern = /(<div class="hero-ctas">)([\s\S]*?)(<\/div>)/g;
    let inserted = false;
    let match;
    while ((match = heroCTAPattern.exec(content)) !== null) {
        if (match[2].includes('<a href=') || match[2].includes('<a href="#')) {
            // Insert the voice-ctas div after the hero-ctas </div>
            const endPos = match.index + match[0].length;
            content = content.slice(0, endPos) + buttonsHtml + content.slice(endPos);
            inserted = true;
            break;
        }
    }

    if (!inserted) {
        console.log(`  ERROR (no hero-ctas markup): ${industry}`);
        return false;
    }

    // 6. Inject modal + JS before </body>
    const bodyCloseIdx = content.lastIndexOf('</body>');
    if (bodyCloseIdx === -1) {
        console.log(`  ERROR (no </body>): ${industry}`);
        return false;
    }
    content = content.slice(0, bodyCloseIdx) + MODAL_HTML_JS + '\n' + content.slice(bodyCloseIdx);

    fs.writeFileSync(filepath, content, 'utf-8');
    console.log(`  OK: ${industry}`);
    return true;
}

function main() {
    console.log('Restyling voice agent buttons on all industry pages...\n');
    let success = 0;
    let failed = 0;
    for (const industry of Object.keys(AGENT_IDS).sort()) {
        if (restylePage(industry)) {
            success++;
        } else {
            failed++;
        }
    }
    console.log(`\nDone: ${success} restyled, ${failed} failed`);
}

main();
