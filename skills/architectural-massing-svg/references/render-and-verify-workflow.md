# Render & verify workflow for massing/site SVGs (2026-06, SpatialCore session)

The browser screenshot path is unreliable for verifying generated geometry — it caches and can
return a corrupted giant-canvas capture. This is the loop that actually worked.

## 1. Generate the SVG with a kept Python script
Write a `gen_*.py` that computes geometry and writes `viewport.svg`. KEEP it — you iterate many
times (contour density, colours, walls). Re-run after every tweak.

## 2. Verify geometry LOCALLY (source of truth, cache-immune)
```bash
rsvg-convert -w 1000 -b "#15140f" viewport.svg -o viewport-check.png
```
Then `vision_analyze(viewport-check.png, "...")`. Iterate here BEFORE touching the browser.
`rsvg-convert` is at `/opt/homebrew/bin/rsvg-convert` on this Mac.

## 3. Inject the verified SVG into the HTML
Regex-replace the contents of the viewport container in one shot:
```python
import pathlib, re
html = pathlib.Path('spatialcore-ui.html').read_text()
svg  = pathlib.Path('viewport.svg').read_text()
html = re.sub(r'(<div class="svgwrap">).*?(</div>\s*<div class="vp-legend">)',
              lambda m: m.group(1)+svg+'</div>\n      <div class="vp-legend">',
              html, count=1, flags=re.DOTALL)
pathlib.Path('spatialcore-ui.html').write_text(html)
```
Confirm with `grep -o polyline file.html | wc -l` etc. that the new SVG actually landed —
the browser may still show the old one even after the file is correct.

## 4. Cache-bust the browser load + clean reload
Browserbase caches `file://` aggressively. Append a bumping query each iteration:
`browser_navigate file:///…/spatialcore-ui.html?v=2` → `?v=3` …
If `vision` reports the OLD content while the file is confirmed new → it's cache; bump v and reload.

## 5. Sanity-check layout before final capture
```js
// browser_console expression
(()=>{const f=document.querySelector('.frame');const svg=document.querySelector('.svgwrap svg');
return JSON.stringify({bodyScroll:document.body.scrollHeight,
  frameH:f&&Math.round(f.getBoundingClientRect().height),
  svgViewBox:svg&&svg.getAttribute('viewBox')});})()
```
On a clean load this should show `bodyScroll == frame height` (e.g. 920). If you see ~11000 /
44000 px, it was a transient reload glitch — reload clean and re-capture, the layout is fine.

## 6. Trim the screenshot margin (Browserbase renders the fixed-width UI in a corner)
```python
from PIL import Image
Image.MAX_IMAGE_PIXELS = None          # full-page captures can exceed PIL's bomb limit
im = Image.open(src).convert('RGB'); W,H = im.size; px = im.load()
def bg(c):  # washi background #ece8db
    r,g,b=c; return abs(r-236)<12 and abs(g-232)<12 and abs(b-219)<12
right=W
for x in range(W-1,-1,-1):
    if any(not bg(px[x,y]) for y in range(0,H,30)): right=x+1; break
bottom=H
for y in range(H-1,-1,-1):
    if any(not bg(px[x,y]) for x in range(0,W,30)): bottom=y+1; break
crop=im.crop((0,0,right,bottom))
if crop.width>3200:                     # cap delivery size
    crop=crop.resize((3200,int(crop.height*3200/crop.width)), Image.LANCZOS)
crop.save('out.png'); crop.save('out.pdf','PDF',resolution=200.0)
```

## 7. Deliver as FILE/PDF, not inline image
Telegram compresses inline photos to mush — the user explicitly asked for a file/PDF when detail
matters. `crop.save(..., 'PDF', resolution=200.0)` gives a crisp single-page PDF. For a multi-page
set: `first.save('both.pdf','PDF',resolution=200.0,save_all=True,append_images=[second])`.

## Gotchas recap
- Local headless Chrome HANGS on this Mac (updater retry: `DialUpdateService launcher failure …
  posix_spawn failed`). Don't use it for screenshot/PDF. weasyprint (fixed-size pages) or
  Browserbase (flex+SVG) instead.
- `timeout` is not installed by default on macOS — don't wrap commands in it.
- Don't broaden `pkill -f` patterns; an over-broad kill once tripped a "kill gateway process"
  approval prompt. Target the exact session instead.
