#!/usr/bin/env node
/**
 * CDP Browser Interaction & Screenrecorder
 * Interacts with a tool's live UI (clicks, inputs, tabs, mutations)
 * while capturing WebP/JPEG frame sequences or MP4 video via ffmpeg.
 */
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const args = process.argv.slice(2);
const opt = (name, def) => {
  const i = args.indexOf(`--${name}`);
  if (i === -1) return def;
  const vals = [];
  for (let j = i + 1; j < args.length && !args[j].startsWith('--'); j++) vals.push(args[j]);
  return vals.length ? vals : true;
};

const URL = opt('url', ['http://127.0.0.1:3000'])[0];
const OUT_MP4 = opt('out', ['/tmp/recording.mp4'])[0];
const DURATION_SEC = Number(opt('duration', ['6'])[0]);
const FPS = Number(opt('fps', ['8'])[0]);
const CHROME = opt('chrome', ['google-chrome'])[0];

const PORT = 9500 + Math.floor(Math.random() * 400);
const TMP_FRAMES = `/tmp/frames-${PORT}`;
fs.mkdirSync(TMP_FRAMES, { recursive: true });

const chrome = spawn(CHROME, [
  '--headless=new',
  `--remote-debugging-port=${PORT}`,
  '--no-first-run',
  '--no-default-browser-check',
  '--mute-audio',
  '--window-size=1280,800',
  `--user-data-dir=/tmp/record-cdp-${PORT}`,
  'about:blank',
], { stdio: 'ignore' });

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let ws; let seq = 0; const pending = new Map();

async function connect() {
  for (let i = 0; i < 60 && !ws; i++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
      const page = list.find((t) => t.type === 'page');
      if (page) {
        ws = new WebSocket(page.webSocketDebuggerUrl);
        await new Promise((resolve, reject) => {
          ws.onopen = resolve;
          ws.onerror = reject;
          setTimeout(resolve, 1000);
        });
      }
    } catch {}
    if (!ws) await sleep(150);
  }
  if (!ws) throw new Error('Chrome failed to connect');
  ws.onmessage = (e) => {
    const d = JSON.parse(e.data);
    if (d.id && pending.has(d.id)) {
      pending.get(d.id)(d.result || d.error);
      pending.delete(d.id);
    }
  };
}

const send = (method, params = {}) => new Promise((resolve) => {
  const id = ++seq;
  pending.set(id, resolve);
  ws.send(JSON.stringify({ id, method, params }));
});

async function main() {
  await connect();
  await send('Page.enable');
  await send('DOM.enable');
  await send('Emulation.setDeviceMetricsOverride', {
    width: 1280,
    height: 800,
    deviceScaleFactor: 1,
    mobile: false
  });

  await send('Page.navigate', { url: URL });
  await sleep(1500);

  // Perform dynamic interactions in the page
  const totalFrames = DURATION_SEC * FPS;
  const frameIntervalMs = Math.floor(1000 / FPS);

  console.log(`Starting real interaction recording for ${URL} (${DURATION_SEC}s, ${totalFrames} frames)...`);

  for (let frame = 0; frame < totalFrames; frame++) {
    // Inject active user interactions
    if (frame === Math.floor(totalFrames * 0.2)) {
      await send('Runtime.evaluate', {
        expression: `
          // Click primary buttons, tabs, or toggles
          const btns = Array.from(document.querySelectorAll('button, [role="button"], [role="tab"], input[type="checkbox"]'));
          const target = btns.find(b => b.innerText.includes('Run') || b.innerText.includes('Scan') || b.innerText.includes('Inspect') || b.innerText.includes('Mirror') || b.innerText.includes('Execute') || b.innerText.includes('Test')) || btns[0];
          if (target) { target.click(); }
        `
      });
    } else if (frame === Math.floor(totalFrames * 0.5)) {
      await send('Runtime.evaluate', {
        expression: `
          // Type into inputs or scroll
          const inputs = Array.from(document.querySelectorAll('input[type="text"], textarea'));
          if (inputs.length > 0) {
            inputs[0].value = 'sovereign_verify_token_99';
            inputs[0].dispatchEvent(new Event('input', { bubbles: true }));
          }
          window.scrollBy({ top: 250, behavior: 'smooth' });
        `
      });
    } else if (frame === Math.floor(totalFrames * 0.75)) {
      await send('Runtime.evaluate', {
        expression: `
          window.scrollBy({ top: -200, behavior: 'smooth' });
        `
      });
    }

    // Capture screenshot frame
    const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality: 75 });
    if (shot && shot.data) {
      const framePath = path.join(TMP_FRAMES, `frame_${String(frame).padStart(5, '0')}.jpg`);
      fs.writeFileSync(framePath, Buffer.from(shot.data, 'base64'));
    }

    await sleep(frameIntervalMs);
  }

  // Compile frames into lightweight MP4 with ffmpeg
  const ffmpeg = spawn('ffmpeg', [
    '-y',
    '-framerate', String(FPS),
    '-i', path.join(TMP_FRAMES, 'frame_%05d.jpg'),
    '-c:v', 'libx264',
    '-pix_fmt', 'yuv420p',
    '-preset', 'fast',
    '-crf', '28',
    OUT_MP4
  ]);

  await new Promise((resolve) => ffmpeg.on('close', resolve));

  // Clean up
  fs.rmSync(TMP_FRAMES, { recursive: true, force: true });
  fs.rmSync(`/tmp/record-cdp-${PORT}`, { recursive: true, force: true });
  chrome.kill();

  console.log(`Saved interaction recording to: ${OUT_MP4} (${(fs.statSync(OUT_MP4).size / 1024).toFixed(1)} KB)`);
}

main().catch(err => {
  console.error("Recording error:", err);
  chrome.kill();
  process.exit(1);
});
