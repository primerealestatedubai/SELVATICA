// analyse the click on a room in the 3008 tour: per-frame log of state + presented video frames (mediaTime jumps). node test134.js <from-room|-> <to-room>
const { chromium } = require('playwright'); const serve = require('./lib_serve.js'); const fs = require('fs');
(async () => {
  const from = process.argv[2] || '-', to = process.argv[3] || 'dining';
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } }); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await serve(p, process.cwd() + '/site2'); await p.goto('http://app.test/index_test.html'); await p.waitForTimeout(4000);
  await p.evaluate(() => window.__tower.goFloor());
  while ((await p.evaluate(() => window.__tower.mode)) !== 'floor') await p.waitForTimeout(100);
  await p.waitForTimeout(9000);
  await p.click('#pbTour');
  await p.waitForFunction(() => window.__tower.walk.state().act === 'F0', null, { timeout: 30000, polling: 50 });
  await p.waitForTimeout(1500);
  const settle = async () => { for (let i = 0; i < 80; i++) { await p.waitForTimeout(400); const s = await p.evaluate(() => window.__tower.walk.state()); if (!s.moving && i > 2) return s; } };
  await settle();
  if (from !== '-') {
    for (const r of from.split(',')) { const vis = await p.evaluate(s => { const e = document.querySelector(s); return !!e && e.offsetParent !== null; }, '.tb[data-r=' + r + ']'); if (!vis) { await p.click('.tb-cv'); await p.waitForTimeout(500); } await p.click('.tb[data-r=' + r + ']'); await p.waitForTimeout(800); await settle(); await p.waitForTimeout(1200); }
  }
  console.log('start', JSON.stringify(await p.evaluate(() => { const s = window.__tower.walk.state(); return { tau: s.tau, clip: s.clip, act: s.act }; })));
  await p.evaluate(() => {
    const L = window.__log = { raf: [], vfc: [] }; const vids = [...document.querySelectorAll('video[data-key]')];
    window.__vids = vids;
    vids.forEach(v => { (function cb(now, md) { L.vfc.push({ t: +now.toFixed(1), k: v.getAttribute('data-key'), mt: +md.mediaTime.toFixed(4), pf: md.presentedFrames, rate: v.playbackRate }); v.requestVideoFrameCallback(cb); })(0, { mediaTime: 0, presentedFrames: 0 }); L.vfc.pop(); v.requestVideoFrameCallback(function cb(now, md) { L.vfc.push({ t: +now.toFixed(1), k: v.getAttribute('data-key'), mt: +md.mediaTime.toFixed(4), pf: md.presentedFrames, rate: v.playbackRate }); v.requestVideoFrameCallback(cb); }); });
    (function f(t) { const s = window.__tower.walk.state(); const act = vids.find(v => v.style.opacity === '1' || +v.style.opacity > 0); const snap = document.getElementById('wsnap');
      L.raf.push({ t: +t.toFixed(1), tau: s.tau, wT: s.wT, mv: s.moving, act: s.act, vis: vids.filter(v => +v.style.opacity > 0).map(v => v.getAttribute('data-key') + ':' + (+v.style.opacity).toFixed(2) + '@' + v.currentTime.toFixed(2) + (v.paused ? 'p' : '') + (v.seeking ? 'S' : '') + 'x' + v.playbackRate.toFixed(2)).join(' '), snap: snap ? +getComputedStyle(snap).opacity : 0 }); requestAnimationFrame(f); })(performance.now());
  });
  const t0 = Date.now(); await p.evaluate(() => window.__log.t0 = performance.now());
  const vis = await p.evaluate(s => { const e = document.querySelector(s); return !!e && e.offsetParent !== null; }, '.tb[data-r=' + to + ']'); if (!vis) { await p.click('.tb-cv'); await p.waitForTimeout(500); }
  await p.evaluate(() => window.__log.tclick = performance.now()); await p.click('.tb[data-r=' + to + ']');
  await p.waitForTimeout(1000); await settle(); await p.waitForTimeout(800);
  const L = await p.evaluate(() => window.__log); fs.writeFileSync('w/t134_' + from.replace(/,/g, '_') + '_' + to + '.json', JSON.stringify(L));
  const r = L.raf.filter(x => x.t >= L.tclick - 50); let prev = null; const out = [];
  r.forEach((x, i) => { if (i % 3 === 0 || (prev && prev.act !== x.act)) out.push(((x.t - L.tclick) | 0) + 'ms tau=' + x.tau + ' mv=' + (x.mv ? 1 : 0) + ' snap=' + x.snap.toFixed(2) + ' | ' + x.vis); prev = x; });
  console.log(out.slice(0, 140).join('\n'));
  const mx = L.raf.filter(x => x.t >= L.tclick).map((x, i, a) => i ? x.t - a[i - 1].t : 0); console.log('max rAF gap after click', Math.max(...mx).toFixed(0), 'ms; errors', JSON.stringify(errs)); await b.close();
})();
