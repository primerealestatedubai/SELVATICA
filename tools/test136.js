// record what is actually painted (CDP screencast) while clicking a room in the 3008 tour; node test136.js <from|-> <to>
const { chromium } = require('playwright'); const serve = require('./lib_serve.js'); const fs = require('fs');
(async () => {
  const from = process.argv[2] || '-', to = process.argv[3] || 'dining';
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 960, height: 540 } });
  await serve(p, process.cwd() + '/site2'); await p.goto('http://app.test/index_test.html'); await p.waitForTimeout(4000);
  await p.evaluate(() => window.__tower.goFloor());
  while ((await p.evaluate(() => window.__tower.mode)) !== 'floor') await p.waitForTimeout(100);
  await p.waitForTimeout(9000); await p.click('#pbTour');
  await p.waitForFunction(() => window.__tower.walk.state().act === 'F0', null, { timeout: 30000, polling: 50 }); await p.waitForTimeout(1500);
  const settle = async () => { for (let i = 0; i < 80; i++) { await p.waitForTimeout(400); const s = await p.evaluate(() => window.__tower.walk.state()); if (!s.moving && i > 2) return s; } };
  await settle();
  if (from !== '-') { for (const r of from.split(',')) { const vis = await p.evaluate(s => { const e = document.querySelector(s); return !!e && e.offsetParent !== null; }, '.tb[data-r=' + r + ']'); if (!vis) { await p.click('.tb-cv'); await p.waitForTimeout(500); } await p.click('.tb[data-r=' + r + ']'); await p.waitForTimeout(800); await settle(); await p.waitForTimeout(1200); } }
  const vis = await p.evaluate(s => { const e = document.querySelector(s); return !!e && e.offsetParent !== null; }, '.tb[data-r=' + to + ']'); if (!vis) { await p.click('.tb-cv'); await p.waitForTimeout(500); }
  const cdp = await p.context().newCDPSession(p); const frames = []; let n = 0;
  cdp.on('Page.screencastFrame', async f => { frames.push({ ts: f.metadata.timestamp, data: f.data }); try { await cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }); } catch (e) {} });
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 60, maxWidth: 960, maxHeight: 540, everyNthFrame: 1 });
  await p.waitForTimeout(300); const tclick = Date.now() / 1000; await p.click('.tb[data-r=' + to + ']');
  await p.waitForTimeout(1000); await settle(); await p.waitForTimeout(600);
  await cdp.send('Page.stopScreencast');
  const dir = 'w/sc_' + from.replace(/,/g, '_') + '_' + to; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const meta = frames.map((f, i) => { fs.writeFileSync(dir + '/' + String(i).padStart(4, '0') + '.jpg', Buffer.from(f.data, 'base64')); return { i, t: +(f.ts - tclick).toFixed(3) }; });
  fs.writeFileSync(dir + '/meta.json', JSON.stringify(meta)); console.log('frames', frames.length); await b.close();
})();
