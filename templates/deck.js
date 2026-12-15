(() => {
  const all = [...document.querySelectorAll('article')];
  const route = all.filter(a => a.dataset.role === 'main');
  const body = document.body;
  const dialog = document.querySelector('dialog');
  const search = dialog.querySelector('input');
  const canvas = document.querySelector('canvas');
  const pen = canvas.getContext('2d');
  const button = key => document.querySelector('[data-action="' + key + '"]');
  let current = route[0], anchor = current, presenter, start = null, elapsed = 0;
  let reading = false, drawing = false;
  let measured = new Map();
  // Pause the main-route timer during appendix detours. Revisits add to the same ID.
  let running = false;
  function record() {
    if (start === null) return;
    const delta = (performance.now() - start) / 1000;
    elapsed += delta;
    measured.set(current.id, (measured.get(current.id) || 0) + delta);
    start = null;
  }
  function resume() {
    if (running && main(current)) start = performance.now();
  }
  function exportRun() {
    record();
    const values = [...measured].filter(([,v]) => v > 0).map(([k,v]) => [k,Math.max(.01,+v.toFixed(2))]);
    const json = JSON.stringify({seconds:Object.fromEntries(values),stalls:{}},null,2);
    const a = presenter.document.createElement('a');
    a.href = URL.createObjectURL(new Blob([json],{type:'application/json'}));
    a.download = 'run.json';
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href),1000);
    resume();
  }
  const main = a => route.includes(a);
  const next = () => route[route.indexOf(anchor) + 1];
  const title = a => a.id + ' · ' + a.querySelector('h2').textContent;
  const match = filter => all.filter(a =>
    (a.id + ' ' + a.textContent).toLowerCase().includes(filter.trim().toLowerCase()));
  const consoleOpen = () => presenter && !presenter.closed;
  function list(target, filter, select) {
    target.replaceChildren();
    for (const a of match(filter)) {
      const b = document.createElement('button');
      b.textContent = (main(a) ? '' : '＋ ') + title(a);
      b.onclick = () => select(a);
      target.append(b);
    }
  }
  function clear() {
    canvas.width = innerWidth;
    canvas.height = innerHeight;
    drawing = false;
  }
  function draw(on) {
    canvas.hidden = !on;
    button('draw').setAttribute('aria-pressed', String(on));
  }
  canvas.onpointerdown = e => {
    canvas.setPointerCapture(e.pointerId);
    drawing = true;
    pen.strokeStyle = '#e04432';
    pen.lineWidth = 5;
    pen.lineCap = 'round';
    pen.beginPath();
    pen.moveTo(e.clientX, e.clientY);
  };
  canvas.onpointermove = e => {
    if (drawing) {
      pen.lineTo(e.clientX, e.clientY);
      pen.stroke();
    }
  };
  canvas.onpointerup = canvas.onpointercancel = () => { drawing = false; };
  addEventListener('resize', clear);
  function show(a, focus = false) {
    if (!a) return;
    record();
    current = a;
    resume();
    if (main(a)) anchor = a;
    for (const item of all) item.hidden = !reading && item !== a;
    button('back').hidden = main(a);
    if (location.hash !== '#' + a.id) history.replaceState(null, '', '#' + a.id);
    if (focus) a.focus({preventScroll:true});
    if (reading) a.scrollIntoView();
    clear();
    draw(false);
    updatePresenter();
  }
  function seconds() {
    return elapsed + (start === null ? 0 : (performance.now() - start) / 1000);
  }
  function time(v) {
    const n = Math.floor(Math.abs(v));
    return Math.floor(n/60) + ':' + String(n%60).padStart(2, '0');
  }
  function tick() {
    if (!consoleOpen()) return;
    const clock = presenter.document.querySelector('output');
    const target = route.slice(0,route.indexOf(anchor)+1).reduce((sum,a) => sum + Number(a.dataset.seconds),0);
    const delta = target - seconds();
    clock.textContent = (!running ? '暫停 ' : !main(current) ? '附錄暫停 ' : '') + time(seconds()) + ' · ' + anchor.id + ' ' +
      (delta < 0 ? '落後 ' : '至本頁預計結束還有 ') + time(delta);
  }
  function updatePresenter() {
    if (!consoleOpen()) return;
    const doc = presenter.document;
    const preview = a => a.querySelector('.frame').cloneNode(true);
    const upcoming = main(current) ? next() : anchor;
    doc.querySelector('.screens').replaceChildren(preview(current), upcoming ? preview(upcoming) : '結束');
    doc.querySelector('aside').replaceChildren(...Array.from(current.querySelector('aside').children,
      p => p.cloneNode(true)));
    doc.querySelector('[data-action=back]').hidden = main(current);
    tick();
  }
  function present() {
    if (consoleOpen()) return presenter.focus();
    presenter = window.open('', '_blank', 'popup,width=1050,height=860');
    if (!presenter) return alert('請允許彈出講者視窗，或使用離線講者包。');
    const doc = presenter.document;
    doc.title = '講者';
    doc.documentElement.lang = document.documentElement.lang;
    doc.head.append(document.querySelector('style').cloneNode(true));
    doc.body.className = 'console';
    doc.body.innerHTML = '<div class="screens"></div><output></output>' +
      '<button id="timer">開始／暫停</button> <button id="zero">計時歸零</button> ' +
      '<button id="export">下載彩排紀錄</button> ' +
      '<button data-action="prev">←</button> <button data-action="next">→</button> ' +
      '<button data-action="back">返回</button><aside></aside>' +
      '<input type="search" aria-label="搜尋附錄" placeholder="搜尋附錄與主講頁"><div class="choices"></div>';
    doc.querySelector('#timer').onclick = () => {
      record();
      running = !running;
      resume();
      tick();
    };
    doc.querySelector('#zero').onclick = () => {
      elapsed = 0; start = null; running = false; measured.clear(); tick();
    };
    doc.querySelector('#export').onclick = exportRun;
    const input = doc.querySelector('input');
    input.oninput = () => list(doc.querySelector('.choices'), input.value, a => {
      show(a);
      input.blur();
    });
    input.oninput();
    doc.querySelectorAll('[data-action]').forEach(b => b.onclick = () => action(b.dataset.action));
    doc.addEventListener('keydown', keys);
    updatePresenter();
  }
  function action(key) {
    if (body.classList.contains('black')) {
      body.classList.remove('black');
      return;
    }
    switch (key) {
      case 'next': show(main(current) ? next() : anchor); break;
      case 'prev': show(main(current) ? route[route.indexOf(anchor)-1] : anchor); break;
      case 'back': show(anchor,true); break;
      case 'black': body.classList.add('black'); break;
      case 'draw': draw(canvas.hidden); break;
      case 'clear': clear(); break;
      case 'present': present(); break;
      case 'index':
        search.value = '';
        search.oninput();
        dialog.showModal();
        search.focus();
        break;
      case 'read':
        if (reading) {
          record();
          const here = all.find(a => a.getBoundingClientRect().bottom > innerHeight/3);
          if (here) current = here;
        }
        reading = !reading;
        body.className = reading ? 'reading' : 'live';
        button('read').textContent = reading ? '播放 R' : '閱讀 R';
        show(current,true);
        break;
    }
  }
  function keys(e) {
    if (dialog.open || e.altKey || e.metaKey || e.ctrlKey) return;
    if (e.target.matches('input,textarea,select,[contenteditable]')) {
      if (e.key === 'Escape') e.target.blur();
      return;
    }
    if (e.key === ' ' && e.target.matches('button,summary')) return;
    const k = e.key.toLowerCase();
    if (reading && ['arrowleft','arrowright','pageup','pagedown',' '].includes(k)) return;
    const key = {arrowright:'next',pagedown:'next',' ':'next',arrowleft:'prev',pageup:'prev',
                 i:'index',p:'present',r:'read',b:'black',escape:'back',d:'draw',c:'clear'}[k];
    if (key) { e.preventDefault(); action(key); }
  }
  search.oninput = () => list(document.querySelector('#results'),search.value,a => {
    dialog.close();
    show(a,true);
  });
  document.querySelectorAll('[data-action]').forEach(b => b.onclick = () => action(b.dataset.action));
  document.addEventListener('keydown',keys);
  function deepLink() { show(all.find(a => '#'+a.id === location.hash) || route[0]); }
  addEventListener('hashchange',deepLink);
  addEventListener('beforeunload',() => { if (consoleOpen()) presenter.close(); });
  setInterval(tick,500);
  deepLink();
})();
