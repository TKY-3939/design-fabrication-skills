---
name: architectural-massing-svg
description: Generate programmatic axonometric 3D building-massing and site-plan SVGs (legal envelope, breach zones, topo contours, surveyed boundary, adjacent road, flood line, ghosted neighbour context) for architecture/proptech product UIs, pitch decks, and feasibility diagrams. Use when building SpatialCore-style compliance/optimization viewports, or any "show the building in its site/zoning context" visual. Python-computes the geometry, renders/verifies locally, then embeds into HTML.
metadata:
  hermes:
    tags: [SVG, architecture, massing, axonometric, proptech, site-plan, studio, spatialcore]
    related_skills: [architecture-diagram, claude-design, studio-design]
---

# Architectural Massing & Site-Plan SVG

Build clean, professional **isometric/axonometric** 3D massing diagrams in pure SVG, computed in Python, for architecture/proptech surfaces: a building inside its **legal envelope**, with **breach** highlights, dense **topo contours**, a **surveyed site boundary**, **adjacent road**, **flood line**, and faint **surrounding context buildings**. Output embeds into product UIs (e.g. SpatialCore compliance/optimize viewports) or pitch slides.

This is distinct from `architecture-diagram` (that one is dark cloud/infra topology). Use THIS for physical buildings, sites, zoning, and terrain.

## Projection (the reliable axonometric)

```python
import math
S = 10.0                      # px per metre
cos30 = math.cos(math.radians(30))
def proj(x, y, z, OX, OY):    # x,y ground metres; z up metres
    return (OX + (x*cos30 - y*cos30)*S,
            OY + (x*0.5 + y*0.5)*S - z*S)
```
Collect every point first, compute the bbox, then set `OX/OY` + `viewBox` from it with padding — never hardcode the canvas. `preserveAspectRatio="xMidYMid meet"`, `width="100%"`.

## 🚨 Hard-won pitfalls (each one bit this session)

1. **A solid volume needs ALL FOUR walls or it reads as an open wedge / hollow shell.** If you only draw front + right + top, the viewer sees straight through to the dark interior. Draw the **back wall and left wall first** (behind, in a darker value), then right + front + top. Single biggest "this looks wrong" cause.
2. **The building must NOT be the same colour as the legal envelope.** Same-green building + green envelope = tangled, unreadable. Make the building **neutral stone OR a distinct value**, the envelope a thin dashed olive/green cage. They must separate by colour AND line style.
3. **Read depth by FACE VALUE, not outline alone.** Light roof → mid front → dark side (and darkest back). Add a bright top-edge `polyline` highlight along the silhouette so steps/ridges pop. Flat single-fill volumes look like a glitch.
4. **Stepped/terraced massing draws as floating blocks unless the riser faces connect them.** Prefer ONE enclosed solid with a sloped top following the 斜線 setback over separate stacked boxes — unless you explicitly draw every vertical connecting face.
5. **Topo contours: dense + bright or invisible.** 4 sparse lines ≠ a topo map. Generate ~40–60 parallel isolines (sweep an offset `c` over `a*x + b*y = c`), step ~0.6 m. Minor contours `#807d60` @0.7px/0.9 opacity, index (every 5th) `#b0ac80` @1.2px with a `+NN` elevation label. Too-dark contours (#4f4f3f on near-black) render as nothing — brighten until visible against the dark ground.
6. **Surrounding context buildings = very light + translucent.** Neighbour massing at ~8–14% fill, thin grey outline (#7d8290 @0.45 opacity), drawn back-to-front. Keeps the subject building (solid, opaque, with red breach + green envelope) as the clear focus while adding urban context. Doubles as visual proof of a "Google/GIS import" data story.
7. **Draw order = painter's algorithm.** Ground → contours → context buildings (back→front) → road → boundary → flood → subject building faces (back walls→side→windows→front→top) → breach overlay → envelope wireframe on top.
8. **"Zoom in" = raise `S` (px/m) AND tighten the context crop together.** This is typically iterated several times. Bumping `S` alone overflows; also shrink the `CX0..CX1 / CY0..CY1` context extent and trim the neighbour ring inward so the subject building grows and stays centred. Target balance: subject building **dominant and detailed**, context buildings/topo/boundary/flood **still visible** at the edges, and the green envelope + boundary corners **not clipped**. Verify each zoom step with the local rsvg render before injecting. Typical progression this session: S 10 → 12.5 → 15.5 with crop tightening at each step.

## Site-context layer kit (what makes it look like a real spatial engine)
- **Surveyed boundary**: dashed olive polygon + square corner survey markers + edge dimension labels ("20.0m"/"25.0m").
- **Adjacent road**: thin dark strip along the frontage with a dashed centreline + width label (e.g. `市道 6.0m`).
- **Flood line**: blue dashed line clipping a corner + light hatch triangle + `浸水 0.5m` label.
- **Legend**: one row per layer with a matching swatch; include JP terms (周辺建物, 浸水想定, 斜線).

## Import-from-Google/GIS + auto-resolved site facts (the data-story UX)
The tool should look like it pulls real spatial data, not hand-typed numbers — verbatim: could have a function of import Google data, and a coordinate should automatically spit out site area + usage type + etc. Build this in the LEFT control panel (keep BOTH Compliance and Optimize modes in parity):
- STEP 1 coordinate/address box, then an IMPORT SITE DATA row of small mono pill-buttons: Google (active) · GIS · 国土地理院 (Japan national geographic authority).
- STEP 2 an AUTO-tagged "Site, auto-resolved" grid — every field framed as derived from the coordinate, not entered: 用途地域 (use district), 敷地面積 (site area), 前面道路 (frontage road, typed e.g. 市道), 建蔽率/容積率, 地盤 (ground level +NN m GL), 高低差 (slope), 日影 zone, 防火地域, and a dedicated blue-accented 浸水想定 (flood hazard) row.
- The ghosted neighbour buildings in the viewport visually back up the imported-surrounding-context claim.
- When you enrich one mode's left panel (GL/slope/flood + import row), MIRROR it to the other so the pair stays consistent.

## ⚙️ Render & verify workflow (CRITICAL — see references)
The cloud browser CACHES and occasionally returns a giant-canvas screenshot. NEVER trust a single browser screenshot for geometry. The procedure that works:
1. Write the SVG to a file with a Python generator script (keep it; you WILL iterate).
2. **Verify geometry locally first** with `rsvg-convert -w 1000 -b "#15140f" viewport.svg -o check.png` → `vision_analyze` the PNG. This is the source of truth, immune to browser cache.
3. Inject the verified SVG into the HTML (regex-replace the `<div class="svgwrap">…</div>` contents).
4. Load the page with a **cache-bust query** (`...html?v=N`, bump N each iteration) and reload CLEAN before the final capture.
5. Trim the screenshot's empty margin in Python (Browserbase renders the fixed-width UI in a corner). Set `Image.MAX_IMAGE_PIXELS = None` and cap width ≤3200 — full-page captures can blow up to 40k px tall on a layout overflow.
6. If body height ≫ the frame height on capture, it was a transient reload glitch — re-check `document.body.scrollHeight` via `browser_console`; a clean reload usually shows the correct fixed height.

Full step list, exact commands, and the rsvg/PIL recipes: `references/render-and-verify-workflow.md`.

## Rendering engine choice (this machine)
- **weasyprint** — reliable for fixed-size pages (decks, single sheets). Weak on flexbox + inline SVG; can drop a flex center column or paginate a wide UI. Add `@page{ size:WIDTHpx HEIGHTpx; margin:0 }` to force one page.
- **rsvg-convert** — best for verifying a standalone SVG quickly.
- **Browserbase browser tool** — correct flex + SVG + web-font rendering; use for the final UI capture. Caches aggressively (cache-bust).
- **Local headless Chrome** — on this Mac it HANGS retrying an updater subprocess (`DialUpdateService launcher failure`). Don't rely on it for screenshots/PDF; use the above instead.

## Design system
Match `studio-design` Sencha tokens for your studio/SpatialCore work: washi/ink surfaces, Outfit (UI) + JetBrains Mono (technical labels/eyebrows), 3px radius, hairlines, olive-tea (#6d7042/#9da177) for the Japan-statute/knowledge layer, a restrained blue for the engine/interactive, red only for breaches/violations. Japanese statutory terms (天空率/日影/斜線/容積率/採光) carry the olive accent.
