// full-tour smoothness check: every room button in order, rAF hitches, page errors; node test130.js <level 20|30>
const { chromium } = require('playwright'); const serve = require('./lib_serve.js');
(async () => {
  const lvl = +process.argv[2] || 20;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } }); const errs = [];
  p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') errs.push(m.type() + ': ' + m.text()); });
  
  await serve(p, process.cwd() + '/site2'); await p.goto('http://app.test/index_test.html'); await p.waitForTimeout(4000);
  await p.evaluate(l => l === 30 ? window.__tower.goFloor() : window.__tower.goFloor20(l), lvl);
  while ((await p.evaluate(() => window.__tower.mode)) !== 'floor') await p.waitForTimeout(100);
  await p.waitForTimeout(9000);
  await p.evaluate(() => { window.__h = { last: performance.now(), max: 0, n: 0, long: 0 }; (function f(t) { const d = t - window.__h.last; window.__h.last = t; if (d > window.__h.max) window.__h.max = d; if (d > 100) window.__h.long++; window.__h.n++; requestAnimationFrame(f); })(performance.now()); });
  const hs = () => p.evaluate(() => { const h = window.__h; const r = { maxMs: Math.round(h.max), long: h.long, frames: h.n }; h.max = 0; h.long = 0; h.n = 0; return r; });
  const st = () => p.evaluate(() => { const s = window.__tower.walk.state(); return { tau: s.tau, clip: s.clip, act: s.act, mv: s.moving }; });
  await p.click('#pbTour'); const t0 = Date.now();
  await p.waitForFunction(() => window.__tower.walk.state().act === 'F0', null, { timeout: 20000, polling: 50 }); console.log('L' + lvl, 'tour ready', Date.now() - t0, 'ms', JSON.stringify(await hs()));
  await p.waitForTimeout(800);
  const rooms = lvl === 20 ? ['dining', 'kitchen', 'island', 'kitchen', 'master', 'closet', 'washroom', 'master', 'bed2', 'living', 'bed2', 'dining', 'master', 'living'] : ['dining', 'kitchen', 'master', 'closet', 'washroom', 'master', 'bed2', 'living', 'kitchen', 'bed2', 'dining', 'living'];
  for (const r of rooms) {
    const sel = '.tb[data-r=' + r + ']'; const vis = await p.evaluate(s => { const e = document.querySelector(s); return !!e && getComputedStyle(e).display !== 'none' && e.offsetParent !== null; }, sel);
    let vis2 = vis; if (!vis) { const cv = await p.$('.tb-cv'); if (cv && await cv.isVisible()) { await cv.click(); await p.waitForTimeout(500); vis2 = await p.evaluate(s => { const e = document.querySelector(s); return !!e && getComputedStyle(e).display !== 'none' && e.offsetParent !== null; }, sel); } }
    if (!vis2) { console.log(' ', r, 'button not visible, skip'); continue; }
    const t = Date.now(); await p.click(sel); await p.waitForTimeout(400);
    let ok = false; for (let i = 0; i < 60; i++) { await p.waitForTimeout(500); const s = await st(); if (!s.mv && s.act && Date.now() - t > 1200) { ok = true; break; } }
    console.log(' ', r.padEnd(9), ok ? 'arrived' : 'NOT SETTLED', (Date.now() - t) + 'ms', JSON.stringify(await st()), JSON.stringify(await hs()));
  }
  await p.mouse.move(640, 360); for (let i = 0; i < 6; i++) { await p.mouse.wheel(0, 400); await p.waitForTimeout(600); } await p.waitForTimeout(4000); console.log('  scroll', JSON.stringify(await st()), JSON.stringify(await hs()));
  const bid = await p.evaluate(() => document.querySelector('[id*=ack]').id); const tb = Date.now(); await p.click('#' + bid);
  await p.waitForFunction(() => window.__tower.mode === 'floor' || !document.getElementById('voutro') || document.getElementById('voutro').style.opacity === '0', null, { timeout: 20000, polling: 100 }).catch(() => {});
  await p.waitForTimeout(2500); console.log('  back', Date.now() - tb, 'ms mode', await p.evaluate(() => window.__tower.mode), JSON.stringify(await hs()));
  console.log('errors', JSON.stringify(errs)); await b.close();
})();
