// Generates 1200x630 blog cover images. Run: node tools/covers.js /tmp/covers.json
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const posts = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = path.join(__dirname, '..', 'celestl-website', 'assets', 'blog');
const mark = fs.readFileSync(path.join(__dirname, '..', 'celestl-website', 'assets', 'logo-mark.svg'), 'utf8').replace('<svg ', '<svg width="52" height="52" ');
const themes = [['rgba(214,120,62,.55)','rgba(52,92,190,.55)'],['rgba(52,92,190,.6)','rgba(128,136,208,.45)'],['rgba(214,120,62,.5)','rgba(128,136,208,.5)']];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  for (const [i, post] of posts.entries()) {
    const [a, c] = themes[i % 3];
    const esc = s => s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
    await p.setContent(`<html><body style="margin:0;width:1200px;height:630px;background:#0A0A0B;color:#F5F5F4;font-family:Inter,Arial,sans-serif;position:relative;overflow:hidden">
<div style="position:absolute;inset:0;background:radial-gradient(700px 460px at 0% 0%,${a},transparent 70%),radial-gradient(760px 520px at 100% 100%,${c},transparent 70%)"></div>
<div style="position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.07) 1px,transparent 1px);background-size:26px 26px"></div>
<div style="position:absolute;right:-120px;top:-120px;width:520px;height:520px;border-radius:50%;border:1px solid rgba(255,255,255,.08)"></div>
<div style="position:absolute;right:-40px;top:-40px;width:360px;height:360px;border-radius:50%;border:1px solid rgba(255,255,255,.08)"></div>
<div style="position:relative;padding:64px 72px;height:100%;box-sizing:border-box;display:flex;flex-direction:column">
<div style="display:flex;align-items:center;justify-content:space-between"><div style="display:flex;align-items:center;gap:14px;font-weight:800;font-size:30px;letter-spacing:-.5px">${mark}Celestl</div>
<span style="font-family:monospace;font-size:18px;letter-spacing:2px;text-transform:uppercase;border:1px solid rgba(255,255,255,.25);padding:8px 16px;border-radius:999px;background:rgba(0,0,0,.25)">${esc(post.tag)}</span></div>
<div style="margin-top:auto;font-weight:800;font-size:${post.title.length > 85 ? 46 : 54}px;line-height:1.1;letter-spacing:-1.5px;max-width:1040px">${esc(post.title)}</div>
<div style="margin-top:24px;font-size:22px;color:#B4B4BD">celestl.in/blog</div></div></body></html>`);
    await p.screenshot({ path: path.join(out, post.slug + '.png') });
  }
  await b.close(); console.log('covers:', posts.length);
})();
