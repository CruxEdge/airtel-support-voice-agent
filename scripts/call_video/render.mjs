// Renders site/kiran-call.mp4 from scene.html and the call recording.
// Usage: node scripts/call_video/render.mjs [seconds to save as stills...]   Needs Google Chrome and ffmpeg. macOS only.
import {spawn, execFileSync} from 'node:child_process';
import {mkdtempSync, writeFileSync, rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join, dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
const here = dirname(fileURLToPath(import.meta.url)), site = join(here, '../../site'), mp3 = join(site, 'kiran-call-60s.mp3');
const FPS = 30, stills = process.argv.slice(2).map(Number), tmp = mkdtempSync(join(tmpdir(), 'call-')), port = 9417, TABS = 5;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${tmp}/p`, '--allow-file-access-from-files', '--hide-scrollbars', 'about:blank'], {stdio: 'ignore'});
try {
  for (let i = 0; ; i++) { try { await fetch(`http://127.0.0.1:${port}/json/version`); break; } catch (e) { if (i > 80) throw e; await new Promise(r => setTimeout(r, 150)); } }
  const open = async () => {
    const t = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, {method: 'PUT'})).json(), ws = new WebSocket(t.webSocketDebuggerUrl);
    await new Promise(r => ws.onopen = r); let id = 0; const wait = new Map();
    ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) { const w = wait.get(d.id); wait.delete(d.id); d.error ? w[1](new Error(d.error.message)) : w[0](d.result); } };
    const send = (method, params = {}) => new Promise((a, b) => { wait.set(++id, [a, b]); ws.send(JSON.stringify({id, method, params})); });
    await send('Emulation.setDeviceMetricsOverride', {width: 1280, height: 720, deviceScaleFactor: 1.5, mobile: false});
    await send('Page.navigate', {url: 'file://' + join(here, 'scene.html')});
    await new Promise(r => setTimeout(r, 900)); await send('Runtime.evaluate', {expression: 'document.fonts.ready', awaitPromise: true});
    return async t => { const r = await send('Runtime.evaluate', {expression: `seek(${t})`}); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception.description);
      return Buffer.from((await send('Page.captureScreenshot', {format: 'jpeg', quality: 93})).data, 'base64'); };
  };
  if (stills.length) { const s = await open(); for (const t of stills) writeFileSync(join(process.env.OUT || '.', `still-${t}.jpg`), await s(t)); }
  else {
    const n = Math.floor(FPS * +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3])); let next = 0;
    await Promise.all(Array.from({length: TABS}, async () => { const s = await open(); while (next < n) { const f = next++; writeFileSync(join(tmp, `f${String(f).padStart(5, '0')}.jpg`), await s(f / FPS)); } }));
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', FPS, '-i', join(tmp, 'f%05d.jpg'), '-i', mp3, '-c:v', 'libx264', '-crf', '21', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', join(site, 'kiran-call.mp4')]);
  }
} finally { chrome.kill(); await new Promise(r => chrome.once('exit', r)); rmSync(tmp, {recursive: true, force: true, maxRetries: 5}); }
