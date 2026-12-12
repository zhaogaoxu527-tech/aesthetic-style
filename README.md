# aesthetic-style

**English** | [中文](README.zh-CN.md)

An agent skill that delivers UI in a named vendor/brand style — Apple, Google, Samsung, X, MINISO, or any other — at a ~90% fit target.

The core idea: **style is never hardcoded in the skill.** The user names a style; the AI retrieves the vendor's official design specs and representative products on the spot, distills three layers — **design tokens + component grammar + motion** — assembles a temporary spec, and delivers against it. A prebuilt profile library ships only as a retrieval-evidence cache, not an answer key. The same pipeline runs for every vendor, so "works for Samsung, breaks for everyone else" cannot happen by construction.

## Same content, five styles

One page ("One Day in Tai'an", 7 stops, hike/cable-car toggle, detail sheets, dark mode) rebuilt in five vendor styles through the skill pipeline:

| Apple | Google (Material 3) | Samsung (One UI) | MINISO | X |
|---|---|---|---|---|
| ![Apple](docs/images/apple.png) | ![Google](docs/images/google.png) | ![Samsung](docs/images/samsung.png) | ![MINISO](docs/images/miniso.png) | ![X](docs/images/x.png) |

| Style | Tokens | Component grammar | Motion | Verdict |
|---|---|---|---|---|
| **Apple** | Inset grouped lists `#F2F2F7`, white 10px cards, system blue `#007AFF`, frosted nav | Floating Liquid Glass capsule tab bar, grabber sheet, chevrons, iOS switch | True spring integrator (velocity handoff, mid-flight retargeting), dynamic glass highlight | **70/100** on a real device — better than before, still short of 90 |
| **Google** | Baseline purple seed `#6750A4`, tonal surfaces, shape scale, state layers | Pill nav indicator, full-round buttons, segmented button with check, full-width bottom sheet with drag handle, FAB, snackbar | Emphasized easing, duration tokens, enter 400ms / exit 200ms, ripple | Pending user verdict |
| **Samsung** | Light gray `#F2F2F2`, white 26px cards, Samsung blue `#0381FE` | Centered large-title viewing area, text-only bottom tabs, inset bottom dialog with dual blue text buttons, rounded-square badges | Signature curve `cubic-bezier(.22,.25,0,1)`, 100–500ms tiers, depth-blur transitions | User: "this one works" |
| **MINISO** | Brand red `#ED1C24` *(inferred — no public design system)*, cream white, pastel shelf colors | Price-tag cards, rainbow shelf display, sticker badges, raised shopping-bag tab button | Sticker-pop underdamped spring *(self-defined, not counted toward fit)* | Pending user verdict |
| **X** | Black/white, blue `#1D9BF0`, pink `#F91880`, 15px/20px text *(representative-product basis)* | Timeline feed, 1px dividers, no cards, blue-underline tabs, black/white follow pill, feather FAB | Like-button particle burst, full-page push detail | Pending user verdict |

Verdicts are the user's real-device judgment, reported as-is. The delivering AI never scores its own work.

## How it works

1. **Retrieve (4-step path)** — official specs → comparable design-system sites (e.g. llms.txt docs, copy-paste component libraries) → representative products → distill. Every token carries a source link, fetch date, and source tier. User-shared links are a first-class entry point: fetch, verify, extract, cache.
2. **Distill three layers** — tokens (color/type/spacing/radius), component grammar (anatomy, states, anti-examples for 13 component classes), motion (curve/spring, duration tiers, transition patterns, interruption behavior). Recoloring alone is not a style change; component *shape* must change too.
3. **Deliver with a checklist** — dispatch briefs must embed the checklist verbatim; delivery notes must fill it back in (retrieval trace, per-component form table, cross-vendor sameness check, three-gate status).
4. **Verify in three gates** — grammar check → blind review (cover the text: can you still name the vendor?) → pixel anchors. Fit is judged by the user on a real device; the AI may only report "pending".

Honesty rules built in: unverified values never enter a deliverable; vendors with no public spec are graded `official_absent` and inferred values are labeled per item; borrowed motion (e.g. Apple springs for a vendor with no motion spec) is allowed but excluded from the fit numerator; no scores, only status.

## Hard gate

`calibration/review.py --gate` mechanically enforces the pipeline:

- Dispatch brief missing any checklist field → **refused**
- Delivery with incomplete fill-back, unverified values, or unlabeled inferences → **not closed**
- Component form matching another vendor's signature (Apple floating sheet, Google pill nav, Samsung text tabs, X blue-underline tabs, MINISO price-tag card…) → **flagged as style bleed**

Regression fixtures from two real failures (a recolor-only "Google" build and a dispatch that skipped the skill) must be caught by the gate; see `calibration/reviews/gate-regression.md`. The gate fixes process failures, not taste — it cannot raise the aesthetic ceiling.

## Quick start

```bash
git clone https://github.com/zhaogaoxu527-tech/aesthetic-style.git
```

1. Copy `skill/SKILL.md` into your agent's skills directory (Claude Code / Codex / any SKILL.md-compatible runtime).
2. Ask for a style: *"Build this page in Samsung One UI style"* — the skill triggers retrieval, distillation, checklist, and gates.
3. Before dispatching or handing over, run the gate:

```bash
python3 calibration/review.py --gate <brief-or-delivery.json>
python3 calibration/review.py --gate-selftest   # regression fixtures
```

## Repository structure

```
skill/SKILL.md        The skill: retrieval path, distillation templates, gates
calibration/
  profiles/           Retrieval-evidence cache: 10 verified vendor profiles + template
  cases/              10 real failure cases with lessons
  rules/rules.md      Distilled rules (style, motion, verification)
  review.py           Rule checker + --gate hard gate
  reviews/            Research notes, model cross-reviews, feasibility assessment
docs/images/          Five-style demo screenshots
```

## License

MIT. Vendor names and design languages belong to their owners; this project distills publicly documented design principles and does not redistribute vendor assets or logos.
