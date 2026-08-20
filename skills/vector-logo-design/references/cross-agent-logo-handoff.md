# Cross-agent logo handoff

Use this when the user may continue a logo/identity project with another agent. A normal delivery ZIP is not enough: the receiving agent needs the **decision state**, not only the latest files.

## Minimum handoff shape

Create one self-contained folder and ZIP with:

```text
00_READ_ME_FIRST.md
01_CURRENT_PREFERRED/
02_REFERENCE/
03_PREVIOUS_VARIANTS/
04_VISUAL_COMPARISONS/
05_SOURCE_AND_LICENSE/
HANDOFF_MANIFEST.json
```

### `00_READ_ME_FIRST.md`

Record:

- canonical brand name and any visible case stylization
- current preferred result, clearly labeled as current rather than irreversible
- exact locked geometry/components
- exact editable variables
- rejected/superseded variants and why they lost
- transferable qualities from supplied references; explicitly forbid tracing when relevant
- production requirements: outlined SVG, vector PDF, PNG previews, no live text/font dependency/raster embedding
- real small-size QA thresholds
- a ready-to-paste continuation prompt for the next agent
- SHA-256 hashes for the current masters and package

### Current preferred

Include the editable master files directly, not only a nested ZIP. Keep the complete production package too when it contains scripts, licenses, manifests, or alternate export sizes.

### References

Include the original user-supplied reference image or document under a descriptive filename. State which abstract qualities may transfer and which literal forms must not be copied.

### Previous variants

Archive only variants that explain a decision or offer a genuine fallback. Label each as `rejected`, `superseded`, or `alternate`; do not make the next agent guess whether a file is still approved.

### Manifest and verification

- recursively hash every file
- integrity-test every nested ZIP before building the outer ZIP
- integrity-test the outer ZIP
- report file count, byte size, and SHA-256
- preserve originals; collect by copying into the handoff folder

## Locked-component rule

Translate conversational corrections into explicit scopes. Example:

- `no rounded edge` may apply only to eye glyph terminals, not the fluffy body outline
- an accepted 115% head transform remains locked while only the wordmark changes
- returning to an earlier eye symbol is a reversion, not permission to blend it with later experiments

The receiving agent must know both **what is locked** and **what may be reconsidered**.

## Worked pattern: examplebrand

The session produced a strong handoff because it distinguished:

- canonical brand `examplebrand` from visible script styling `ExampleBrand`
- locked square-cut katakana `the mascot lettering` mascot eyes from superseded `M.M` tests
- locked mascot geometry/head scale from editable wordmark/lockup decisions
- current Sacramento-based hospitality-signature wordmark from the earlier Inter and rounded custom wordmarks
- inspiration from photographed signage from direct copying

The continuation brief told the next agent to inspect the current masters, supplied reference, and comparison sheets before changing anything, and to improve only the wordmark/lockup unless the user explicitly unlocked the mascot.

## Common failures

- **Latest-files-only handoff:** loses why earlier alternatives were rejected.
- **No case note:** the next agent treats `examplebrand` and visible `ExampleBrand` as contradictory.
- **No lock scope:** a typography revision accidentally redraws the mascot.
- **Nested ZIP without direct masters:** forces avoidable extraction before inspection.
- **Unlabeled alternatives:** the next agent blends rejected and accepted directions.
- **No hashes:** cannot prove the copied handoff matches the approved masters.
