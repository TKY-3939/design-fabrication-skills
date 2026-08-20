# Logo handoff archive audit

Use this after receiving a logo/identity handoff ZIP, before accepting its stated design state or editing any asset.

## 1. Inspect safely before extraction

Inventory the outer ZIP and reject or quarantine entries with:

- absolute paths or `..` traversal
- symlinks
- encrypted payloads that cannot be inspected
- implausible expansion ratios or unexpected executables

Do not run included build scripts during the first pass. Read them as text first.

## 2. Verify integrity recursively

- Run a CRC/integrity test on the outer ZIP and every nested ZIP.
- Recompute each manifest byte size and SHA-256 rather than trusting the manifest.
- Confirm directly exposed current masters are byte-identical to copies inside nested delivery packages.
- Record the outer archive byte size and SHA-256 for future handoff verification.

Hashing a nested ZIP cryptographically covers its payload, but a human-readable recursive manifest is still preferable because it lets the next agent identify individual files without extracting every package.

## 3. Confirm the decision state

Check that the archive clearly distinguishes:

- canonical brand spelling from visible case stylization
- current preferred masters from alternates and superseded variants
- locked geometry from variables that may change
- reference inspiration from literal copying
- current production lockups from older lockups bundled for historical reasons

A nested package under `CURRENT_PREFERRED` can still cause confusion if it contains an older wordmark or lockup. Relabel that asset as superseded/legacy or move it to the previous-variants area.

## 4. Audit SVGs beyond XML validity

An SVG that parses and renders can still be unsuitable for production. Check:

- no live `<text>`, font references, embedded raster images, or external assets
- every `id` is unique across the final combined document
- root `aria-labelledby` points to unique title/description IDs
- named component groups are useful for editing
- linked `<use>` instances have an expanded interchange alternative when importer compatibility matters

### Duplicate-ID trap in combined lockups

Embedding complete child SVG contents often carries each child's `id="title"` and `id="desc"` into the parent. XML validators normally accept duplicate IDs, and the artwork still renders, but DOM queries, CSS, JavaScript, and accessibility labels become ambiguous. Namespace or remove child metadata IDs during assembly; keep one unique root title/description pair.

## 5. Audit PDF and PNG exports

For PDFs, verify:

- the file opens and has the intended page size
- no embedded raster images when a genuine vector handoff is required
- no embedded fonts when all lettering should be outlined

For PNGs, verify:

- transparent production exports actually contain alpha
- presentation previews intentionally use a light or dark background
- the standalone mark is inspected at 2048, 256, and optionally 64 px
- the wordmark and full lockup are tested at their real intended widths

Do not confuse a transparent master displayed against a dark chat viewer with a failed black logo; use a controlled presentation background for visual judgment.

## 6. Check build reproducibility

Included build scripts must be runnable from archive contents alone if they are presented as rebuild sources.

Reject or relabel scripts that:

- hardcode another profile/user's absolute paths
- depend on an omitted intermediate SVG, font, or reference
- merely copy a previously generated file from an external workspace

Prefer archive-relative paths derived from `Path(__file__)`, include every required source, and document the exact command and expected output hashes. If complete reproducibility is not intended, label scripts as provenance snippets rather than build scripts.

## 7. Separate technical acceptance from visual acceptance

Report both:

- **technical status:** integrity, portability, vector purity, reproducibility
- **visual status:** silhouette recognition, glyph readability, wordmark rhythm, weight balance, spacing, and small-size survival

A mark can be technically valid while a semantic micro-detail becomes unreadable at 64 px. State the actual threshold rather than calling the whole logo a failure.