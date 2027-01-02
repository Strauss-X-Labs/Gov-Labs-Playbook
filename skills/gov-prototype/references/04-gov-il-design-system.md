# 04: The government identity, as mandatory constraints and where innovation is free

> Source: Ariel's directive, 2026-12-15, not in the repo (the constraints list, never invent brand specifications, never claim compliance without evidence). Playbook: [מערכת העיצוב הממשלתית (IGDS)](../../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md) (IGDS 3.0, the official Figma file, CC BY 4.0; the component catalogue); [עיצוב ה-Prototype](../../../04-AI/פרומפטים/עיצוב-ה-Prototype.md), "IGDS כבסיס, וחופש מעליו" (IGDS as the base, with freedom on top) and the prototype boundaries (Ariel, 2026-12-02); the template [prototype.html](../../tools/assets/mvp/prototype.html). External sources: WCAG 2.2 (W3C Recommendation, 12 December 2024); the harhayeda.gov.il design-system guide; GOV.UK pattern guidance. Details are in [06](06-source-library.md). · On 2026-12-29 this file absorbed `design-system.md` from Koral's skill gov-labs-prototype-design (the design-system package order, what is locked and what is flexible, IGDS-GAP, the template versus the package), when the two were merged. Ariel's decision the same day, not in the repo: stay with the government design system, vary it and allow creativity; **replaces** "one service accent".
> **The asset inventory in §2 is as of 2026-12-15.** Re-run §1 at every use.

Used at steps 4 and 7 of [SKILL.md](../SKILL.md).

## §1 Find the design assets before designing

**Verified local assets are authoritative. Never invent an official specification.**

1. **Search the playbook and the venture repo** (in a venture, `.playbook/` as well as the venture's own folders) for:
   - logos and marks: `*.svg`, `*.png`, `*logo*`, `*לוגו*`, `*סמל*`;
   - fonts: `*.woff*`, `*.ttf`, `*.otf`, and font-family declarations;
   - colour palettes and design tokens: `tokens*`, `*.tokens.json`, `:root {` and `--` custom properties in `*.css` and `*.html`;
   - component libraries: `@igds/*` in `package.json`, `igds-*` elements;
   - CSS themes: `theme*`, `*.css`;
   - icons: `icons/`, `*icon*`;
   - existing approved interfaces: the venture's earlier `Prototype.html`, and the designer's work linked in the screen brief;
   - branding guidelines: `*brand*`, `*מיתוג*`, `DESIGN.md`.
2. **Record an inventory** in the design decisions log (section 19): asset · path · source · status (**verified**: traceable to an official source; **local convention**: used in the playbook, not verified against an official source; **provisional**: your decision). Then use them in that order of trust.
3. **Missing assets:** document the gap, make a **provisional** decision, and log it (§9). Never fill a gap from memory of what gov.il "looks like".

**The order of authority for the design system** (from Koral's skill):
1. **A design-system package the team provided**: a code library, a kit, a Figma file. If it has instructions for agents (`CLAUDE.md`, `AGENTS.md`, `ai/`, rules), **read them and follow them; they win over this kit** on components, tokens and what is allowed, except for the two conflicts in §2a (below §2). If it has a checker (lint), run it before delivery.
2. **No package:** the [IGDS standard](../../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md) in the playbook: the component list and the Figma link. A component that exists in IGDS is used by its name, anatomy and states.
3. **Nothing:** the prototype template already carries an IGDS base (the blue, the ink, the font). Outside the template, ask first: "Which design system?" With no answer: a system font with Hebrew, neutrals and one accent, labelled "עיצוב זמני — בלי Design System" (provisional design, no design system).

**The IGDS package (Early Access), when present.** It is the pattern book as well as the component list. Read what the screen's product type points to ([product-types.md](product-types.md)), not everything:

| In the package | What it holds | When to read it |
|---|---|---|
| `AGENTS.md` / `CLAUDE.md`, `ai/IGDS-AGENT-RULES.md` | The rules for agents: official components only, invent nothing, IGDS-GAP | Always, first |
| `ai/IGDS-UI-GUIDE.md` | Type by role, spacing, grid, forms, density, dashboards, navigation, common patterns | Always: the sizes and spacing in [visual-craft.md §1](visual-craft.md) derive from it |
| `ai/IGDS-GUIDELINES-INDEX.md` + `ai/knowledge/` | A guideline card from Figma per component: purpose, when to use and not, anatomy; including the chat UX guidelines | For each component on the screen |
| `ai/IGDS-TOKENS.md` | Tokens: colours, colour families, illustration colours, type, spacing | For colour and sizes |
| `examples/compositions/` + `COMPOSITIONS.md` | Tested screen patterns (filtered table, side menu, error message, status, update history) | When the product type points to one; **only those marked eligible** |
| `examples/mvp/` | Four sample products: service form, requests dashboard, staged flow, admin system | As a reference for the closest type |
| `docs/COLD-START-SCENARIOS.md` | The mistakes agents make with the package, and the human review rubric | At the check (step 9) |
| `scripts/` (`igds.mjs`, `lint-igds.mjs`) | Component search and the checker | Outside the template |

## §2 What exists today (playbook repo, 2026-12-15)

| Asset | Where | Status |
|---|---|---|
| IGDS 3.0: official design system (components, tokens, icons, styles, docs) | [The IGDS standard](../../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md): the link to the Figma Community file, licensed CC BY 4.0 | **Verified reference** for component names and anatomy. The standard itself says its **tokens are not yet verified** ("טרם נכתב"). |
| IGDS component catalogue (73 official components, plus ones extracted from Figma) | The same file, "הרכיבים הסטנדרטיים" (the standard components) | **Verified** names. Use them by name, anatomy and states. |
| The IGDS website (igds.gov.il) | The site | **Not machine-readable.** On 2026-12-15 it returned a JavaScript shell, and `/latest/` returned 404. Nothing was taken from it. |
| The harhayeda.gov.il design-system page | The page | Read on 2026-12-15. A landing page that says the system exists, matters for consistency and accessibility, and links to IGDS. **No concrete specifications.** |
| Template tokens and fonts | [prototype.html](../../tools/assets/mvp/prototype.html), the `:root` block | **Local convention, IGDS-style, unverified against the official file.** Values are below. |
| Logos, State emblem, gov.il marks, font files, icon set, CSS theme, illustration library | Not found anywhere in the repo | **Missing.** The template draws its own icons. The IGDS standard says it found no official illustration library. |
| Code library (`@igds/core-web`, `@igds/tokens`, `@igds/icons`) | Named in the IGDS standard | In a private registry. Its usage guidelines are not yet in the playbook. **Do not install.** |
| A vendored IGDS kit (checked 2026-12-29) | The unmerged branch `feature/igds-code-library` (Koral, 2026-11-13): `igds-code-library/govlab-igds-kit/` with copies of the three packages, the tokens CSS and Rubik fonts, 290 web components generated from Figma, Figma specs, and agent instructions | **Not in the playbook, and not licensed for publishing:** `@igds/core-web` and `@igds/icons` declare no licence, `@igds/tokens` says "TBD". Its `LICENSE-STATUS.md`: use inside the development environment; publishing needs the IGDS owners' written approval. Never upload or sync it to an outside service (including a design system in Claude Design, [02 §15](02-visual-direction.md)) without that approval. |

**Template tokens** (redefinable inside `.vw` in T1; the starting point for T2). The contrast ratios on white were computed on 2026-12-15 with the WCAG relative-luminance formula. Re-check them on the real backgrounds.

| Token | Value | Role | On white |
|---|---|---|---|
| `--brand` | `#0068F5` | Primary blue: primary button, accent | about 4.9:1. Passes 4.5:1 with little margin. Not for small text. |
| `--brand-h` · `--brand-p` | `#0057CC` · `#0045A3` | Hover · pressed, links, small blue text | `--brand-p` about 8.8:1 |
| `--soft` · `--tint` · `--info-bg` · `--nh` | `#EBF3FF` · `#B7D6FF` · `#E8F0FC` · `#F2F6FD` | Light surfaces | Surfaces, not text |
| `--ink` · `--ink2` · `--dis` | `#0C3058` · `#466186` · `#5C697A` | Text · secondary text · disabled | `--ink2` about 6.3:1 · `--dis` about 5.6:1 |
| `--div` · `--line` | `#B5C7E2` · `rgba(181,199,226,.55)` | Dividers | **Not** for component boundaries that need 3:1 |
| `--err`/`--err-bg` · `--ok`/`--ok-bg` · `--warn`/`--warn-bg` | `#A72223`/`#FFCBCB` · `#347314`/`#DDFFCD` · `#A35200`/`#FFECC2` | Semantic: error · success · warning | Text colours about 7.3, 5.8 and 5.6:1 on white |
| `--badge` · `--focus` | `#C93435` · `#FFDD00` | Notification badge · **focus outline** (3 px, offset 2) | The focus colour is used as an outline |
| `--font` | `"Rubik", "Assistant", "Arial Hebrew", Arial, sans-serif` | Template font stack (Google Fonts: Rubik 300–700, Assistant 400/600/700) | The official IGDS typeface is **not verified** in the repo |

## §2a The template and the IGDS package: two conflicts, resolved

- **⚠ Components:** the package's rules say "only IGDS components, through the kit". The playbook's prompt says "HTML, CSS and SVG, no libraries", through the template's building blocks. **In the Day 5 prototype, the template wins**, and the package serves as a reference: component names, anatomy, tokens, the scale and the patterns. Each building block in use maps to its IGDS counterpart ([product-types.md](product-types.md)) and follows its guideline card. Another reason: the prototype is published as a shared page, and the kit's code has no distribution licence, so it is never loaded in a published page. A prototype outside the template (T2, after Day 5) follows the package, with its kit and checker.
- **⚠ Colour tokens:** the package's `IGDS-TOKENS.md` says "interface colours only from `--igds-base-color-*`". This kit also uses `--igds-ref-*` (real tokens; the checker accepts them) in two places only: **the tones of the blue range** (surfaces, a highlighted zone, data visualization; never components or buttons) and **the context colour** (where [visual-craft.md §2](visual-craft.md) allows it). This follows Koral (2026-12-07, 2026-12-13) and Ariel (2026-12-29): the DS is blue, in its whole range, and the creativity is inside it.

## §3 Mandatory constraints

These hold in every target. Breaking one is a defect; the ones marked **blocker** fail the completion gate ([SKILL.md §7](../SKILL.md)).

**Identity and trust**
- **Prototype identity, not the official one** (Ariel, 2026-12-02). Show the service's name, a letter mark, and the tag "אב-טיפוס" (prototype). **No State emblem, no gov.il logo, no gov.il address or URL.** In T1 the browser address is fictional, with `prototype.app` as the default. **(Blocker.)**
- **A recognizable government identity anyway**, carried by the base: IGDS blue and ink, the backgrounds, the template font, IGDS components by name and anatomy, calm and precise composition, and plain language.
- **Semantic colours keep their meaning everywhere.** Green is always OK, red always an error, amber always a warning, blue info always informational. Never use a semantic colour as decoration or as a context colour.
- **The primary blue and the template's tokens stay IGDS** (`--brand`, `--brand-h`, `--brand-p`, `--soft`, `--tint`, `--nh`, `--ink`; the `frame` stays `blue`). The primary action, links, selection, focus and progress are in that blue. Creative colour goes into new variables (`--x-*`), by the rules in [visual-craft.md §2](visual-craft.md).
- **A component that exists in IGDS is used as IGDS defines it**: its name, its anatomy, its states. Design above it; don't reinvent it. **A missing component** is not invented "in IGDS style": compose it from existing components, and log it as **IGDS-GAP** (what was needed, what was built instead). The full mapping to the official system is done with the designer, after the day.
- **Locked:** the semantic colours in their meaning, the font, existing components, and no State emblem or gov.il logo unless the team provided them. **Flexible:** layout, order, the composition of components within a screen, states, illustrations.
- **Never claim formal compliance** (brand, IS 5568, WCAG) without evidence from a real audit. The review reports "checked: …", never "compliant". **(Blocker.)**

**Language and direction**
- Hebrew language quality, full RTL, correct mixed Hebrew and English ([rtl.md](rtl.md)), and responsive behaviour designed per device ([product-types.md](product-types.md)).

**Accessibility**
- **The legal frame for Israeli government services is Israeli Standard 5568.** The sources disagree on which WCAG version it maps to, and the mapping is not verified. **The internal bar is WCAG 2.2 AA plus the Israeli modifications** ([accessibility.md](accessibility.md)). Core functionality that is not accessible is a **blocker**.
- Keyboard navigation, contrast, screen-reader semantics, visible focus, reduced motion, and targets of at least 44×44 px (the playbook's bar).

**Communication, privacy, simulation**
- Clear, plain language (§7, [02 §13](02-visual-direction.md)).
- User trust and transparency: AI is labelled, sources are shown, and there is always a route to a person ([03 §6](03-conversational-visual-ui.md), [03 §9](03-conversational-visual-ui.md)).
- Privacy and data minimization (§7). **Synthetic data only.** Real personal data is a **blocker**.
- Simulations are clearly distinguished from real government decisions, submissions, services or approvals (§8). **(Blocker if misleading.)**

## §4 Where innovation is free

The government graphic language defines the **building blocks**. It does not prescribe the **experience**. Free to design:
- the interaction model and the experience architecture: conversation, the workspace, direct manipulation, and their topology;
- composition and layout per screen and per device, including asymmetry, scale contrast, and a full-colour surface at the bold moments;
- the bold moments and the core-moment treatment ([02 §7](02-visual-direction.md)), and the signature components ([07](07-signature-moments.md));
- **the whole blue range, and one or two context colours** where they mean something ([visual-craft.md §2](visual-craft.md)). A context colour never collides with a semantic colour, and it passes contrast where it carries text or boundaries;
- **weights and one display number** within the template font and the IGDS sizes ([visual-craft.md §1](visual-craft.md));
- the illustration style (one, drawn as SVG) and the icon treatment (one set, one stroke);
- motion that explains change;
- **new components IGDS lacks**, chiefly the conversation patterns: bubbles, quick replies, the composer, the workspace sync. Build them on IGDS foundations (tokens, focus, the type scale, Button, Tag) and document them in the log (section 11) as "new, not in IGDS".

## §5 RTL and bidirectional text

**Moved on 2026-12-29 to [rtl.md](rtl.md)**, merged with Koral's RTL rules. It is the single place for RTL and mixed-direction text.

## §6 Accessibility

**Moved on 2026-12-29 to [accessibility.md](accessibility.md)**, merged with Koral's IS 5568 checklist. It holds the bar (IS 5568 as the legal frame; WCAG 2.2 AA as the internal bar; 44×44 targets) and the checklist.

## §7 Plain language, trust and privacy

- **Plain language:** say what the person gets and what they must do, in their words. One idea per sentence. Define any unavoidable term inline. Avoid bureaucratic passive voice.
- **Trust:** say who operates the service (generic: "הגורם המזמין", the commissioning body, or the service name), what the agent is, what happens to the data, and how to reach a person. Never use dark patterns: no pre-ticked consent, no confirm-shaming, no hidden cancel.
- **Data minimization:** ask only what this step needs. Explain why ("למה צריך את זה?", why is this needed?). Prefill from what is known instead of asking again. Show what is stored and allow it to be corrected.
- **Synthetic data:** fictional names, ID-like numbers, addresses, amounts and dates that look real but are clearly not someone's. **An undefined data value gets a plausible sample value**, labelled once per screen ("הנתונים לדוגמה", sample data) and listed in the log; text the team must write stays a quiet `[X]` ([visual-craft.md §1](visual-craft.md)).

## §8 Honest simulation

- **Always visible:** "אב-טיפוס · הנתונים לדוגמה" (prototype, sample data). The T1 template shows this.
- **At consequential moments**, meaning confirmations, submissions, approvals and payments: "בסימולציה — לא נשלח לשום גוף" (simulated, nothing was sent to any body), or a similar line in the same voice.
- **Never** render a real reference-number format of a real system as if issued, real ministry names as the sender, or the State emblem or gov.il marks. Use generic owners: "הגורם המזמין" (the commissioning body), "הרשות" (the authority).
- **In the review:** a "Simulation boundaries" section that says what is scripted, what is fake, and what would be needed to make it real.

## §9 Provisional design decisions

When an asset or specification is missing, decide, and record the decision in the design decisions log (section 19):

| Decision | Why | Basis | What would verify or replace it |
|---|---|---|---|
| Context colour `--x-ctx: #…` | DNA line: "…" | Closest IGDS colour family | The designer's mapping to IGDS 3.0 tokens |
| Icon set: drawn SVG, 1.75 px stroke | No official icon set in the repo | Template icons | IGDS icons (`@igds/icons`) when available |

Provisional decisions are allowed and expected. **Unlabelled** ones are defects.
