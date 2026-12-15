# 04: The government identity, as mandatory constraints and where innovation is free

> Source: Ariel's directive, 2026-12-15, not in the repo (the constraints list, never invent brand specifications, never claim compliance without evidence). Playbook: [מערכת העיצוב הממשלתית (IGDS)](../../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md) (IGDS 3.0, the official Figma file, CC BY 4.0; the component catalogue); [עיצוב ה-Prototype](../../../04-AI/פרומפטים/עיצוב-ה-Prototype.md), "IGDS כבסיס, וחופש מעליו" (IGDS as the base, with freedom on top) and the prototype boundaries (Ariel, 2026-12-02); the template [prototype.html](../../tools/assets/mvp/prototype.html). External sources: WCAG 2.2 (W3C Recommendation, 12 December 2024); the harhayeda.gov.il design-system guide; GOV.UK pattern guidance. Details are in [06](06-source-library.md).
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
2. **Record an inventory** in the design brief (section 14): asset · path · source · status (**verified**: traceable to an official source; **local convention**: used in the playbook, not verified against an official source; **provisional**: your decision). Then use them in that order of trust.
3. **Missing assets:** document the gap, make a **provisional** decision, and log it (§9). Never fill a gap from memory of what gov.il "looks like".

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

## §3 Mandatory constraints

These hold in every target. Breaking one is a defect; the ones marked **blocker** fail the completion gate ([SKILL.md §7](../SKILL.md)).

**Identity and trust**
- **Prototype identity, not the official one** (Ariel, 2026-12-02). Show the service's name, a letter mark, and the tag "אב-טיפוס" (prototype). **No State emblem, no gov.il logo, no gov.il address or URL.** In T1 the browser address is fictional, with `prototype.app` as the default. **(Blocker.)**
- **A recognizable government identity anyway**, carried by the base: IGDS blue and ink, the backgrounds, the template font, IGDS components by name and anatomy, calm and precise composition, and plain language.
- **Semantic colours keep their meaning everywhere.** Green is always OK, red always an error, amber always a warning, blue info always informational. Never use a semantic colour as decoration or as the service accent.
- **A component that exists in IGDS is used as IGDS defines it**: its name, its anatomy, its states. Design above it; don't reinvent it. The full mapping to the official system is done with the designer, after the day.
- **Never claim formal compliance** (brand, IS 5568, WCAG) without evidence from a real audit. The review reports "checked: …", never "compliant". **(Blocker.)**

**Language and direction**
- Hebrew language quality, full RTL, correct mixed Hebrew and English, and responsive behaviour (§5, [02 §7](02-visual-direction.md)).

**Accessibility**
- **The legal frame for Israeli government services is Israeli Standard 5568.** The playbook's prompt cites it as WCAG 2.1 AA; this kit did not verify that mapping. **The kit's internal bar is WCAG 2.2 AA** (§6). Core functionality that is not accessible is a **blocker**.
- Keyboard navigation, contrast, screen-reader semantics, visible focus, reduced motion, and targets of at least 44×44 px (the playbook's bar).

**Communication, privacy, simulation**
- Clear, plain language (§7, [02 §9](02-visual-direction.md)).
- User trust and transparency: AI is labelled, sources are shown, and there is always a route to a person ([03 §6](03-conversational-visual-ui.md), [03 §9](03-conversational-visual-ui.md)).
- Privacy and data minimization (§7). **Synthetic data only.** Real personal data is a **blocker**.
- Simulations are clearly distinguished from real government decisions, submissions, services or approvals (§8). **(Blocker if misleading.)**

## §4 Where innovation is free

The government graphic language defines the **building blocks**. It does not prescribe the **experience**. Free to design:
- the interaction model and the experience architecture: conversation, the workspace, direct manipulation, and their topology;
- composition and layout per screen and per device, including asymmetry, scale contrast, and one full-colour moment;
- the signature element and the core-moment treatment ([02 §4](02-visual-direction.md));
- **one service accent**, with tints derived from it. It must not collide with a semantic colour, and it must pass contrast where it carries text or boundaries;
- typography **scale and weights** within the template font;
- the illustration style (one, drawn as SVG) and the icon treatment (one set, one stroke);
- motion that explains change;
- **new components IGDS lacks**, chiefly the conversation patterns: bubbles, quick replies, the composer, the workspace sync. Build them on IGDS foundations (tokens, focus, the type scale, Button, Tag) and document them in the brief (section 9) as "new, not in IGDS".

## §5 RTL and bidirectional text: engineering rules

- `<html lang="he" dir="rtl">` (the template already sets this). English islands get `lang="en"`.
- **Use CSS logical properties:**
  - `margin-inline-start/end`, `padding-inline`, `inset-inline-start/end`;
  - `border-inline-start/end`, `text-align: start/end`;
  - `float: inline-start`.

  Never `left`/`right` for layout direction. Exceptions are things that must not flip: a progress fill tied to a number, a clock, a media scrubber.
- **Mirror directional icons:** arrows, "next" (points **left** in RTL), "back", chevrons, the send icon. **Don't mirror:** checkmarks, logos, clocks, numbers, media play, or icons of real objects.
- **Isolate LTR runs** so they don't reorder the line. Phone numbers, IDs, dates, fractions ("3/4" must not become "4/3"), amounts, emails, URLs and code each get a `dir="ltr"` span, `<bdi>`, or `unicode-bidi: isolate`. Inputs: `dir="auto"` for free text; `dir="ltr"` plus the right `inputmode` and `autocomplete` for phone, email, ID and numbers.
- **Formats:** dates `DD.MM.YYYY`, as the playbook writes them; time in 24 hours; amounts with ₪ written consistently in one style across the product; thousands separators.
- **Hebrew typography:** no italic for Hebrew (use weight or colour); no letter-spacing on running Hebrew text; line height about 1.5–1.6; avoid all-caps logic (Hebrew has no case, so English labels shouldn't be all caps either).
- **Mixed lines:** check punctuation at the line end when the line ends with English or a number. Wrap the English with `<bdi>`.
- **Test** with real Hebrew strings at their longest realistic length, and with mixed strings ("קוד אימות: 4821", verification code 4821; "ID 123456789"; "PDF, עד 5MB", PDF, up to 5 MB).

## §6 Accessibility checklist (WCAG 2.2 AA, internal bar)

Check these on the rendered prototype ([05 §4](05-build-and-polish.md)). This is not a compliance audit.

| Criterion (level) | What to check in a prototype |
|---|---|
| 1.3.1 Info and Relationships (A) | Headings, lists, labels and groups are real semantics, not only visual |
| 1.3.2 Meaningful Sequence (A) | The DOM order matches the RTL reading order |
| 1.4.3 Contrast, Minimum (AA) | Text at least 4.5:1, large text at least 3:1, including placeholder, secondary and disabled-but-informative text |
| 1.4.10 Reflow (AA) | Works at 320 CSS px wide without two-dimensional scrolling |
| 1.4.11 Non-text Contrast (AA) | Component boundaries, focus indicators, icons that carry meaning, and chart marks at least 3:1 |
| 1.4.12 Text Spacing (AA) | Nothing clips with line height 1.5×, paragraph spacing 2×, letter spacing 0.12× and word spacing 0.16× |
| 2.1.1 Keyboard · 2.1.2 No Keyboard Trap (A) | Every action is reachable and operable by keyboard; focus can always leave |
| 2.4.3 Focus Order (A) · 2.4.7 Focus Visible (AA) | A logical order; a visible focus ring everywhere (the template uses a 3 px `--focus` outline) |
| 2.4.11 Focus Not Obscured, Minimum (AA, new in 2.2) | Sticky headers, footers, the composer or toasts never fully hide the focused element |
| 2.5.7 Dragging Movements (AA, new) | Any drag has a single-pointer alternative |
| 2.5.8 Target Size, Minimum (AA, new) | At least 24×24 CSS px. **The playbook's bar is 44×44.** |
| 3.2.2 On Input (A) | Choosing an option never changes context without warning |
| 3.3.1 Error Identification (A) · 3.3.3 Error Suggestion (AA) | Errors in text, at the field, with a fix |
| 3.3.7 Redundant Entry (A, new) | Information already given is prefilled or selectable, never asked again |
| 3.3.8 Accessible Authentication, Minimum (AA, new) | No memory or puzzle test to sign in. Simulated identification allows paste and password managers. |
| 4.1.2 Name, Role, Value (A) | Custom components (bubbles, chips, checklist items, the composer) expose a name, a role and a state |
| 4.1.3 Status Messages (AA) | "Checking…", "Uploaded" and new agent messages are announced without moving focus ([03 §11](03-conversational-visual-ui.md)) |
| Reduced motion (2.3.3 is AAA; the playbook requires it) | `prefers-reduced-motion: reduce` removes non-essential motion. The template already includes this. |

## §7 Plain language, trust and privacy

- **Plain language:** say what the person gets and what they must do, in their words. One idea per sentence. Define any unavoidable term inline. Avoid bureaucratic passive voice.
- **Trust:** say who operates the service (generic: "הגורם המזמין", the commissioning body, or the service name), what the agent is, what happens to the data, and how to reach a person. Never use dark patterns: no pre-ticked consent, no confirm-shaming, no hidden cancel.
- **Data minimization:** ask only what this step needs. Explain why ("למה צריך את זה?", why is this needed?). Prefill from what is known instead of asking again. Show what is stored and allow it to be corrected.
- **Synthetic data:** fictional names, ID-like numbers, addresses, amounts and dates that look real but are clearly not someone's. Mark any illustrative figure "לדוגמה" (for example). Undefined professional quantities stay `[X]`.

## §8 Honest simulation

- **Always visible:** "אב-טיפוס · הנתונים לדוגמה" (prototype, sample data). The T1 template shows this.
- **At consequential moments**, meaning confirmations, submissions, approvals and payments: "בסימולציה — לא נשלח לשום גוף" (simulated, nothing was sent to any body), or a similar line in the same voice.
- **Never** render a real reference-number format of a real system as if issued, real ministry names as the sender, or the State emblem or gov.il marks. Use generic owners: "הגורם המזמין" (the commissioning body), "הרשות" (the authority).
- **In the review:** a "Simulation boundaries" section that says what is scripted, what is fake, and what would be needed to make it real.

## §9 Provisional design decisions

When an asset or specification is missing, decide, and record the decision in the brief (section 14):

| Decision | Why | Basis | What would verify or replace it |
|---|---|---|---|
| Service accent `#…` | Thesis: "…" | Derived from `--brand` | The designer's mapping to IGDS 3.0 tokens |
| Icon set: drawn SVG, 1.75 px stroke | No official icon set in the repo | Template icons | IGDS icons (`@igds/icons`) when available |

Provisional decisions are allowed and expected. **Unlabelled** ones are defects.
