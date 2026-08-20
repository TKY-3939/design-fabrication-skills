# Reference-Inspired Signature Wordmarks

Use this workflow when a user supplies photographed signage, handwriting, neon lettering, or a hospitality wordmark and asks for typography “like this.”

## Core principle

Extract the **design grammar**, not the source lettering. Do not trace, reproduce distinctive glyphs, or present another brand’s wordmark as a font sample to copy.

Describe the reference through transferable attributes:

- monoline versus contrast calligraphy
- slant and baseline behavior
- connected versus broken rhythm
- opening-capital scale and entry swash
- ascender/descender height
- loop size and counter openness
- terminal and exit-stroke behavior
- overall formality: hospitality signature, casual handwriting, bridal calligraphy, etc.

## Efficient selection workflow

1. Lock the brand spelling and decide whether the visible wordmark may use an opening capital. `examplebrand` as a brand and `ExampleBrand` as a stylized wordmark can coexist, but the distinction must be documented rather than accidental.
2. Shortlist two or three commercially usable/open-license foundations that match the extracted grammar.
3. Render only the relevant brand string in lowercase and opening-capital forms on one internal contact sheet.
4. Select one direction by resemblance **in spirit**, readability, originality, and compatibility with the symbol. Do not deliver a pile of generic font options when one resolved result is requested.
5. Convert the selected result to permanent vector outlines and keep the source font/license only for provenance.

## Shape script fonts correctly

Connected scripts often depend on OpenType `liga`, `calt`, and `kern` behavior. A naïve cmap-to-glyph loop can break joins or spacing.

Use HarfBuzz shaping before outlining:

```bash
python -m pip install uharfbuzz
```

Then shape the exact string with `kern`, `liga`, and `calt` enabled; use returned glyph IDs, advances, and offsets to place FontTools outlines. Record the visible sequence and case in the manifest.

## Originality and production rules

- A photographed sign is a style reference, not geometry to trace.
- Preserve only high-level rhythm and character; choose a different glyph construction.
- Never claim font-derived outlines are fully custom lettering.
- Ensure final SVGs contain no `<text>`, `font-family`, or embedded `<image>`.
- Include the OFL/license and source font when redistribution is permitted and useful.
- Keep the standalone wordmark and mascot lockup as separate primary assets.

## Lockup QA

A thin signature and a bold mascot can feel unrelated. Check:

- whether the opening capital provides enough visual mass to balance the symbol
- clear separation between mascot and entry swash
- vertical alignment around the visual center, not only bounding-box center
- standalone wordmark readability around 256 px wide
- complete lockup readability around 512 px wide
- thin-stroke survival on transparent previews and dark viewer backgrounds

Do not alter an accepted mascot while changing its wordmark. Compose from the preserved mascot master and verify the named symbol/eye geometry remains intact.

## examplebrand worked decision

For the supplied hospitality-neon reference, internal studies compared Sacramento, Allura, and Italianno in lowercase and opening-capital forms. Sacramento with an opening capital gesture best retained a flowing connected rhythm without drifting into bridal calligraphy. The public brand remained `examplebrand`; the visible stylization was documented as `ExampleBrand`. The saved square-cut katakana `the mascot lettering` eye mascot remained unchanged.
