#!/usr/bin/env python3
"""
Add ElevenLabs Voice Agent buttons to all 15 industry landing pages.
Injects: CSS, two hero buttons, modal HTML, and JS.
Idempotent: checks for openVoiceChat before injecting.
"""

import os
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Agent IDs per industry: (demo_receptionist, sales_closer)
AGENT_IDS = {
    "roofer":               ("agent_7701khqc7xfreayvvwh5362g9kek", "agent_8401khqehw77f41ae3c4e9wa1nz3"),
    "lawyer":               ("agent_7401khqc7yxgf3qsqb204fnhdfd3", "agent_1501khqehxpmfqct5d7ecjn3tjg4"),
    "doctor":               ("agent_3701khqc80baf96v8sewx6pgtw73", "agent_2901khqehz5kfj1r32nf41nbhj4p"),
    "aesthetician":         ("agent_2001khqc8205fycve7a9j4f8xe30", "agent_9401khqej0n9fhnsk7xz8qf864hm"),
    "accountant":           ("agent_2301khqc83dmee0vgfw19cp89txd", "agent_4001khqej243fp9sq6b7514e17rr"),
    "dentist":              ("agent_6901khqc84vkf919xy9tgbp5w2z7", "agent_8101khqej3g7ehqt6hvbvqce6gw9"),
    "real-estate":          ("agent_1001khqc869wexxr0r8wmjw6t1ae", "agent_5501khqej4x9ekptwftq16zfdn86"),
    "plumber":              ("agent_2301khqc87pre5xrfg0kf7y8gvgd", "agent_9101khqejac9f8w91peq0hpw9qe2"),
    "hvac":                 ("agent_6301khqc899xfmw8cc7vb7fwkpdn", "agent_8201khqejbzjejqbqvjhqpqfjwd3"),
    "personal-trainer":     ("agent_4101khqc8apefvcsaerw3m2pyf9p", "agent_9601khqejdbtfy8swgnq57n31fc6"),
    "restaurant":           ("agent_2801khqc8cjjfgp8r59pgdqjfp07", "agent_5201khqejepqfwgbp5crtt5jqygn"),
    "wedding-photographer": ("agent_8701khqc8dyxebgv1sgtps4bzvxw", "agent_2301khqejg55f80affm5w0ytxp9f"),
    "auto-repair":          ("agent_0901khqc8fdfev49n6myfgapnvn0", "agent_2701khqejhv3eqwra4f6vrpjg2de"),
    "chiropractor":         ("agent_4101khqc8gx6fx08548rf3znj9y3", "agent_8201khqejkwxf5y99crxej6xg7q9"),
    "financial-advisor":    ("agent_3301khqc8jbje09rpty38fp6gtbc", "agent_9501khqejnbafbbrfm72d50tmr77"),
}

# Pages that use cta-secondary instead of btn btn-secondary
CTA_STYLE_PAGES = {"auto-repair", "chiropractor", "financial-advisor"}

VOICE_CSS = """
        /* Voice Agent Modal */
        .voice-modal-overlay {
            display: none;
            position: fixed;
            inset: 0;
            background: rgba(0, 0, 0, 0.85);
            z-index: 10000;
            justify-content: center;
            align-items: center;
            backdrop-filter: blur(4px);
        }
        .voice-modal-overlay.active {
            display: flex;
        }
        .voice-modal {
            background: #1a1a2e;
            border-radius: 16px;
            padding: 2rem;
            width: 90%;
            max-width: 480px;
            position: relative;
            box-shadow: 0 25px 60px rgba(0,0,0,0.5);
            text-align: center;
        }
        .voice-modal-close {
            position: absolute;
            top: 12px;
            right: 16px;
            background: none;
            border: none;
            color: #fff;
            font-size: 1.75rem;
            cursor: pointer;
            opacity: 0.7;
            transition: opacity 0.2s;
            z-index: 1;
        }
        .voice-modal-close:hover { opacity: 1; }
        .voice-modal h3 {
            color: #fff;
            margin-bottom: 0.5rem;
            font-size: 1.25rem;
        }
        .voice-modal p {
            color: #aaa;
            margin-bottom: 1.5rem;
            font-size: 0.9rem;
        }
        .voice-modal elevenlabs-convai {
            display: block;
            margin: 0 auto;
        }
        .btn-voice, a.btn-voice {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 0.75rem 1.5rem;
            border-radius: 8px;
            font-weight: 600;
            font-size: 0.9rem;
            cursor: pointer;
            text-decoration: none;
            border: 2px solid rgba(255,255,255,0.2);
            background: rgba(255,255,255,0.05);
            color: #fff;
            transition: all 0.3s ease;
        }
        .btn-voice:hover, a.btn-voice:hover {
            background: rgba(255,255,255,0.12);
            border-color: rgba(255,255,255,0.35);
            transform: translateY(-1px);
        }
"""

def make_buttons_html(industry, demo_id, sales_id):
    """Generate two voice CTA buttons for the hero section."""
    return f'''
                        <a href="javascript:void(0)" onclick="openVoiceChat('{demo_id}', 'AI Receptionist Demo', 'Listen to how AI answers calls for your business')" class="btn-voice">
                            &#x1F3A7; Listen To Demo
                        </a>
                        <a href="javascript:void(0)" onclick="openVoiceChat('{sales_id}', 'Talk To Sales', 'Chat with our AI sales specialist about your business needs')" class="btn-voice">
                            &#x1F4DE; Talk To Our Sales Team
                        </a>'''

MODAL_HTML_JS = '''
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
    </script>
    <script src="https://elevenlabs.io/convai-widget/index.js" async></script>
'''


def inject_page(industry):
    filepath = os.path.join(SCRIPT_DIR, industry, "index.html")
    if not os.path.exists(filepath):
        print(f"  SKIP (not found): {filepath}")
        return False

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Idempotency check
    if 'openVoiceChat' in content:
        print(f"  SKIP (already injected): {industry}")
        return True

    demo_id, sales_id = AGENT_IDS[industry]

    # 1. Inject CSS before </style> (first occurrence)
    style_close = content.find('</style>')
    if style_close == -1:
        print(f"  ERROR (no </style>): {industry}")
        return False
    content = content[:style_close] + VOICE_CSS + "\n    " + content[style_close:]

    # 2. Inject buttons into hero-ctas div
    # Find the hero-ctas div in the HTML body (not in CSS)
    # Look for <div class="hero-ctas"> in the actual markup
    buttons_html = make_buttons_html(industry, demo_id, sales_id)

    # Find the hero-ctas div that contains actual <a> tags (body markup, not CSS)
    hero_ctas_pattern = r'(<div class="hero-ctas">.*?)(</div>)'
    # We need the one in the body, which contains <a href=
    matches = list(re.finditer(hero_ctas_pattern, content, re.DOTALL))
    inserted = False
    for m in matches:
        if '<a href=' in m.group(1) or '<a href="#' in m.group(1):
            # This is the body markup hero-ctas, insert before </div>
            insert_pos = m.end(1)
            content = content[:insert_pos] + buttons_html + "\n                    " + content[insert_pos:]
            inserted = True
            break

    if not inserted:
        print(f"  ERROR (no hero-ctas markup): {industry}")
        return False

    # 3. Inject modal + JS before </body>
    body_close = content.rfind('</body>')
    if body_close == -1:
        print(f"  ERROR (no </body>): {industry}")
        return False
    content = content[:body_close] + MODAL_HTML_JS + "\n" + content[body_close:]

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"  OK: {industry}")
    return True


def main():
    print("Adding ElevenLabs Voice Agent buttons to industry pages...\n")
    success = 0
    failed = 0
    for industry in sorted(AGENT_IDS.keys()):
        result = inject_page(industry)
        if result:
            success += 1
        else:
            failed += 1
    print(f"\nDone: {success} injected, {failed} failed")


if __name__ == "__main__":
    main()
