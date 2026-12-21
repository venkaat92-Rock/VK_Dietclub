// Renders index.html to a 1080x1920, 30 fps MP4 by screenshotting each frame
// and piping it into ffmpeg.
// Usage: node render.js <output.mp4> [cover.png] [--preview]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');

const FPS = 30, DURATION = 30;
const [out, cover] = process.argv.slice(2).filter(a => !a.startsWith('--'));
const preview = process.argv.includes('--preview');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'index.html'));
  await page.evaluate(() => document.fonts.ready);

  if (cover) {
    await page.evaluate(() => render(2.5));
    await page.screenshot({ path: cover });
  }
  if (preview) {
    // One still per scene, for checking the layout.
    for (const t of [2.5, 5.5, 9.5, 13.5, 17.5, 21.5, 25.5, 29]) {
      await page.evaluate(t => render(t), t);
      await page.screenshot({ path: `${out}-${t}.png` });
    }
    await browser.close();
    return;
  }

  const ff = spawn('ffmpeg', [
    '-y', '-loglevel', 'error',
    '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=48000',
    '-shortest', '-c:v', 'libx264', '-preset', 'slow', '-crf', '20',
    '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-c:a', 'aac', '-b:a', '128k',
    '-movflags', '+faststart', out,
  ], { stdio: ['pipe', 'inherit', 'inherit'] });

  const frames = FPS * DURATION;
  for (let i = 0; i < frames; i++) {
    await page.evaluate(t => render(t), i / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0) console.log(`frame ${i}/${frames}`);
  }
  ff.stdin.end();
  await new Promise((res, rej) => ff.on('close', c => (c === 0 ? res() : rej(new Error('ffmpeg exit ' + c)))));
  await browser.close();
  console.log('done:', out);
})();
