const fs = require('fs');
const path = require('path');

const industries = [
  'accountant', 'aesthetician', 'auto-repair', 'chiropractor', 'dentist',
  'doctor', 'financial-advisor', 'hvac', 'lawyer', 'personal-trainer',
  'plumber', 'real-estate', 'restaurant', 'roofer', 'wedding-photographer'
];

const baseDir = __dirname;

const offerBarCSS = `
        /* Sticky Offer Bar */
        .offer-bar {
            position: fixed;
            top: 60px;
            left: 0;
            right: 0;
            z-index: 999;
            background: linear-gradient(90deg, #1a0a00, #2a1200, #1a0a00);
            border-bottom: 1px solid rgba(232,93,4,0.3);
            padding: 0.6rem 0;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 1.5rem;
            flex-wrap: wrap;
            box-shadow: 0 4px 20px rgba(0,0,0,0.5);
        }
        .offer-bar .offer-text {
            font-size: 0.85rem;
            font-weight: 600;
            color: #fff;
        }
        .offer-bar .offer-text .price-old {
            text-decoration: line-through;
            color: #888;
            margin-right: 0.25rem;
        }
        .offer-bar .offer-text .price-new {
            color: #e85d04;
            font-size: 1.1rem;
            font-weight: 800;
        }
        .offer-bar .offer-timer {
            display: flex;
            gap: 0.4rem;
            align-items: center;
        }
        .offer-bar .timer-unit {
            background: rgba(232,93,4,0.15);
            border: 1px solid rgba(232,93,4,0.3);
            border-radius: 4px;
            padding: 0.2rem 0.5rem;
            text-align: center;
            min-width: 36px;
        }
        .offer-bar .timer-unit .tn {
            font-size: 0.95rem;
            font-weight: 800;
            color: #e85d04;
            display: block;
            line-height: 1;
        }
        .offer-bar .timer-unit .tl {
            font-size: 0.45rem;
            color: #888;
            text-transform: uppercase;
            letter-spacing: 0.1em;
        }
        .offer-bar .timer-sep {
            color: #e85d04;
            font-weight: 700;
            font-size: 0.9rem;
        }
        .offer-bar .offer-cta-btn {
            background: #e85d04;
            color: #fff;
            font-size: 0.75rem;
            font-weight: 700;
            padding: 0.5rem 1.25rem;
            border-radius: 4px;
            text-decoration: none;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            transition: all 0.3s;
            white-space: nowrap;
        }
        .offer-bar .offer-cta-btn:hover {
            background: #f48c06;
            transform: translateY(-1px);
        }
        @media (max-width: 768px) {
            .offer-bar { top: 56px; padding: 0.5rem 1rem; gap: 0.75rem; }
            .offer-bar .offer-text { font-size: 0.75rem; }
            .offer-bar .offer-cta-btn { padding: 0.4rem 1rem; font-size: 0.7rem; }
        }`;

const offerBarHTML = `
    <!-- Sticky Offer Bar -->
    <div class="offer-bar">
        <div class="offer-text">Custom Website: <span class="price-old">$4,997</span> <span class="price-new">$1,000</span> today only</div>
        <div class="offer-timer">
            <div class="timer-unit"><span class="tn" id="obH">00</span><span class="tl">hr</span></div>
            <span class="timer-sep">:</span>
            <div class="timer-unit"><span class="tn" id="obM">00</span><span class="tl">min</span></div>
            <span class="timer-sep">:</span>
            <div class="timer-unit"><span class="tn" id="obS">00</span><span class="tl">sec</span></div>
        </div>
        <a href="#contact" class="offer-cta-btn">Book Call &rarr;</a>
    </div>`;

const offerBarScript = `
    <script>
    (function(){
        var d=new Date(),dl=new Date(d.getFullYear(),d.getMonth(),d.getDate(),23,59,59);
        function u(){var r=dl-new Date();if(r<=0){dl=new Date();dl.setDate(dl.getDate()+1);dl.setHours(23,59,59,0);r=dl-new Date();}
        var h=Math.floor(r/36e5),m=Math.floor(r%36e5/6e4),s=Math.floor(r%6e4/1e3);
        var hE=document.getElementById('obH'),mE=document.getElementById('obM'),sE=document.getElementById('obS');
        if(hE)hE.textContent=h<10?'0'+h:h;if(mE)mE.textContent=m<10?'0'+m:m;if(sE)sE.textContent=s<10?'0'+s:s;}
        u();setInterval(u,1000);
    })();
    </script>`;

let successCount = 0;
let errorCount = 0;

for (const industry of industries) {
  const filePath = path.join(baseDir, industry, 'index.html');

  if (!fs.existsSync(filePath)) {
    console.log(`[SKIP] ${industry}/index.html - file not found`);
    errorCount++;
    continue;
  }

  let html = fs.readFileSync(filePath, 'utf8');
  const originalLength = html.length;

  // ===== 1. Remove old .pricing-offer CSS block =====
  // Match from "/* Pricing Offer Banner */" or ".pricing-offer {" all the way through all .pricing-offer rules
  // Strategy: find the "/* Pricing Offer" comment and remove everything until the next non-.pricing-offer rule or </style>
  const pricingCSSRegex = /\s*\/\* Pricing Offer[^*]*\*\/[\s\S]*?\.pricing-offer\s+\.savings\s*\{[^}]*\}\s*/;
  if (pricingCSSRegex.test(html)) {
    html = html.replace(pricingCSSRegex, '\n');
    console.log(`  [OK] ${industry}: Removed .pricing-offer CSS`);
  } else {
    // Fallback: remove all lines containing .pricing-offer from the style block
    // Find the <style>...</style> block and remove .pricing-offer rules
    const allPricingRules = /[ \t]*\.pricing-offer[^{]*\{[^}]*\}\s*/g;
    const beforeFallback = html.length;
    html = html.replace(allPricingRules, '');
    // Also remove the comment
    html = html.replace(/\s*\/\* Pricing Offer[^\n]*\*\/\s*/g, '\n');
    if (html.length !== beforeFallback) {
      console.log(`  [OK] ${industry}: Removed .pricing-offer CSS (fallback method)`);
    } else {
      console.log(`  [WARN] ${industry}: No .pricing-offer CSS found`);
    }
  }

  // ===== 2. Remove old pricing offer HTML section =====
  // Match from "<!-- Pricing Offer -->" through the next </section>
  const pricingHTMLRegex = /\s*<!-- Pricing Offer -->[\s\S]*?<\/section>\s*/;
  if (pricingHTMLRegex.test(html)) {
    html = html.replace(pricingHTMLRegex, '\n\n    ');
    console.log(`  [OK] ${industry}: Removed pricing offer HTML section`);
  } else {
    console.log(`  [WARN] ${industry}: No pricing offer HTML section found`);
  }

  // ===== 3. Remove old countdown script (the one with cdHours/cdMinutes/cdSeconds) =====
  const countdownScriptRegex = /\s*<script>\s*\(function\(\)\s*\{[\s\S]*?cdHours[\s\S]*?\}\)\(\);\s*<\/script>/;
  if (countdownScriptRegex.test(html)) {
    html = html.replace(countdownScriptRegex, '');
    console.log(`  [OK] ${industry}: Removed old countdown script`);
  } else {
    console.log(`  [WARN] ${industry}: No old countdown script found`);
  }

  // ===== 4. Add new offer bar CSS before </style> =====
  const styleCloseIndex = html.indexOf('</style>');
  if (styleCloseIndex !== -1) {
    html = html.slice(0, styleCloseIndex) + offerBarCSS + '\n' + html.slice(styleCloseIndex);
    console.log(`  [OK] ${industry}: Added offer bar CSS`);
  } else {
    console.log(`  [ERROR] ${industry}: No </style> tag found`);
  }

  // ===== 5. Add body padding-top for sticky bar =====
  // Find the body CSS rule and add padding-top: 40px
  const bodyRuleRegex = /(body\s*\{[^}]*)(overflow-x:\s*hidden;\s*\})/;
  if (bodyRuleRegex.test(html)) {
    html = html.replace(bodyRuleRegex, '$1overflow-x: hidden;\n            padding-top: 40px;\n        }');
    console.log(`  [OK] ${industry}: Added body padding-top`);
  } else {
    // Try a more generic approach - find body { ... } and add padding-top
    const bodyGenericRegex = /(body\s*\{)/;
    if (bodyGenericRegex.test(html)) {
      html = html.replace(bodyGenericRegex, '$1\n            padding-top: 40px;');
      console.log(`  [OK] ${industry}: Added body padding-top (generic method)`);
    } else {
      console.log(`  [WARN] ${industry}: Could not find body rule to add padding-top`);
    }
  }

  // ===== 6. Add offer bar HTML right after </nav> (the first/main nav close) =====
  // We need the first </nav>, not any nested ones
  // The main nav closes with "    </nav>" at indentation level 1
  const navCloseRegex = /(<\/nav>)/;
  if (navCloseRegex.test(html)) {
    html = html.replace(navCloseRegex, '$1' + offerBarHTML);
    console.log(`  [OK] ${industry}: Added offer bar HTML after </nav>`);
  } else {
    console.log(`  [ERROR] ${industry}: No </nav> tag found`);
  }

  // ===== 7. Add new countdown script before </body> =====
  const bodyCloseIndex = html.indexOf('</body>');
  if (bodyCloseIndex !== -1) {
    html = html.slice(0, bodyCloseIndex) + offerBarScript + '\n' + html.slice(bodyCloseIndex);
    console.log(`  [OK] ${industry}: Added new countdown script`);
  } else {
    console.log(`  [ERROR] ${industry}: No </body> tag found`);
  }

  // Write the file
  fs.writeFileSync(filePath, html, 'utf8');
  const newLength = html.length;
  console.log(`  [DONE] ${industry}: ${originalLength} -> ${newLength} bytes (${newLength > originalLength ? '+' : ''}${newLength - originalLength})\n`);
  successCount++;
}

console.log(`\n========================================`);
console.log(`Processed: ${successCount} files successfully, ${errorCount} errors/skips`);
console.log(`========================================`);
