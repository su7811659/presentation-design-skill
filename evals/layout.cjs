// Optional browser regression check. Requires Playwright with Chromium installed.
const launchChromium = require('../scripts/chromium.cjs');
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');

(async () => {
  const browser = await launchChromium();
  try {
    const page = await browser.newPage({ offline: true });
    const src = fs.readFileSync(path.join(__dirname, '../scripts/check-layout.js'), 'utf8');
    const probe = options => page.evaluate(src + '(' + JSON.stringify(options) + ')');
    await page.setContent(`<section>
      <button role="tab">圖表</button><button>播放</button>
      <details><summary>更多</summary><button>展開後</button></details>
      <div id="list" style="height:40px;overflow:auto">
        <div style="height:100px">第一筆</div><button>第二筆</button>
      </div>
      <div id="clip" style="height:5px;overflow:hidden">clipped</div>
    </section>`);
    const initial = await probe({root:'section'});
    assert.equal(initial.inventory.tabs, 1);
    assert.equal(initial.inventory.buttons, 1);
    assert.equal(initial.inventory.disclosures, 1);
    assert.match(initial.renderedText, /第二筆/);
    assert.doesNotMatch(initial.inventory.visible, /第二筆|展開後/);
    assert(initial.findings.some(f => f.boundary === '#clip'));
    await page.click('summary');
    await page.locator('#list').evaluate(el => {el.scrollTop = el.scrollHeight});
    const changed = await probe({root:'section', ignore:'#clip'});
    assert.equal(changed.inventory.buttons, 3);
    assert.match(changed.inventory.visible, /展開後.*第二筆/);
    assert.doesNotMatch(changed.inventory.visible, /第一筆|clipped/);
    await assert.rejects(probe({root:'#missing'}), /did not match/);
    console.log('Browser checks passed');
  } finally {
    await browser.close();
  }
})();
