// Evaluate in the browser after displaying a slide. No dependencies or DOM writes.
(async function checkLayout({ root, ignore, tolerance = 2 } = {}) {
  const slide = document.querySelector(root || 'body');
  if (!slide) throw new Error('Slide selector did not match: ' + root);
  await document.fonts.ready;
  await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
  const bounds = slide.getBoundingClientRect();
  if (!bounds.width || !bounds.height) throw new Error('Selected slide has no rendered area');
  const describe = el => el.id ? '#' + el.id : [el.localName, ...el.classList].join('.');
  const findings = [];
  const styles = new Map();
  function style(el) {
    if (!styles.has(el)) styles.set(el, getComputedStyle(el));
    return styles.get(el);
  }
  function visible(el) {
    if (ignore && el.closest(ignore)) return false;
    if (el.checkVisibility) return el.checkVisibility({opacityProperty:true, visibilityProperty:true});
    return style(el).visibility === 'visible' && el.getClientRects().length > 0;
  }
  const clips = /^(hidden|clip|scroll|auto)$/;
  // Keep off-screen scroll content out of first-view counts, but still check clipping.
  function intersects(el, rect) {
    let left = Math.max(0, rect.left), right = Math.min(innerWidth, rect.right);
    let top = Math.max(0, rect.top), bottom = Math.min(innerHeight, rect.bottom);
    for (let box = el; box; box = box.parentElement) {
      const css = style(box);
      const x = box === slide || clips.test(css.overflowX);
      const y = box === slide || clips.test(css.overflowY);
      if (x || y) {
        const r = box.getBoundingClientRect();
        if (x) { left = Math.max(left, r.left); right = Math.min(right, r.right); }
        if (y) { top = Math.max(top, r.top); bottom = Math.min(bottom, r.bottom); }
        if (right <= left || bottom <= top) return false;
      }
    }
    return true;
  }
  const firstView = [];
  const walker = document.createTreeWalker(slide, NodeFilter.SHOW_TEXT);
  const range = document.createRange();
  let checked = 0;
  while (walker.nextNode()) {
    const text = walker.currentNode;
    const el = text.parentElement;
    if (!text.data.trim() || el.closest('script,style,option,svg title,svg desc') || !visible(el)) continue;
    const closed = el.closest('details:not([open])');
    if (closed && !closed.querySelector(':scope > summary')?.contains(el)) continue;
    range.selectNodeContents(text);
    const rects = [...range.getClientRects()].filter(r => r.width && r.height);
    if (!rects.length) continue;
    checked++;
    if (rects.some(rect => intersects(el, rect))) firstView.push(text.data.trim());
    // Include the slide itself as a boundary even with overflow:visible.
    for (let box = el; box; box = box.parentElement) {
      const css = style(box);
      const x = box === slide || clips.test(css.overflowX);
      const y = box === slide || clips.test(css.overflowY);
      if (x || y) {
        const r = box.getBoundingClientRect();
        const excess = {left:0, right:0, top:0, bottom:0};
        for (const t of rects) {
          if (x) {
            excess.left = Math.max(excess.left, r.left - t.left);
            excess.right = Math.max(excess.right, t.right - r.right);
          }
          if (y) {
            excess.top = Math.max(excess.top, r.top - t.top);
            excess.bottom = Math.max(excess.bottom, t.bottom - r.bottom);
          }
        }
        const edges = Object.entries(excess).filter(([,v]) => v > tolerance);
        if (edges.length) {
          findings.push({element:describe(el), boundary:describe(box),
            pixels:Object.fromEntries(edges.map(([k,v]) => [k, Math.ceil(v)]))});
          break;
        }
      }
      if (box === slide) break;
    }
  }
  // Report counts separately so tabs and disclosure buttons are not counted twice.
  const inventory = {visible: firstView.join(' '), buttons: 0, tabs: 0, disclosures: 0};
  for (const el of slide.querySelectorAll('button, [role="button"], [role="tab"], summary, [aria-expanded]')) {
    if (!visible(el) || ![...el.getClientRects()].some(r => intersects(el, r))) continue;
    if (el.matches('[role="tab"]')) inventory.tabs++;
    else if (el.matches('summary, [aria-expanded]')) inventory.disclosures++;
    else inventory.buttons++;
  }
  return {checked, findings, inventory, renderedText: slide.innerText};
})
