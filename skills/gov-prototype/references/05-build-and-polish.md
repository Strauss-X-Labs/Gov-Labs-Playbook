# 05: Build, verify, critique, refine

> Source: Ariel's directive, 2026-12-15, not in the repo (vertical journeys, every control works, the mandatory design-quality loop, viewports, the weighted scorecard, the review document). Adapted, paraphrased:
> - Impeccable: the triage order of `polish`, P0–P3 severity, critique and detector evidence kept apart, the craft-floor checks, Nielsen-based scoring;
> - the Anthropic Frontend Design skill: critique your own work from screenshots;
> - Playwright MCP: its tool set, accessibility snapshots, viewport and media emulation.
>
> Koral's skill gov-labs-prototype-design, merged into this kit on 2026-12-29: the numbers check, the character range, the IGDS review rubric, photographing after motion, pop-ups inside the device, and the three extra questions ([visual-craft.md](visual-craft.md), [product-types.md](product-types.md)). Ariel's directive, 2026-12-29, not in the repo: sample data instead of `X`; more boldness, Aha moments and WOW.
>
> Playbook: [prototype.html](../../tools/assets/mvp/prototype.html) (the template contract in its header comment), [html-preview.sh](../../tools/html-preview.sh), the [MVP agent](../../../04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md), tasks 5 and 6, and the studio critique in [עיצוב ה-Prototype](../../../04-AI/פרומפטים/עיצוב-ה-Prototype.md). Details are in [06](06-source-library.md).

Used at steps 6–10 of [SKILL.md](../SKILL.md).

## §1 Target contracts

### T1: the playbook template (`Prototype.html`)

**Preserve the stack.** The template **is** the stack. The rules come from its header comment and from the MVP agent.

1. **Start point:** an existing `Prototype.html` in the venture. Read its `design` and update it in the same visual language, unless the review shows the concept fails. Otherwise, copy the template and **replace the whole data block** (`id="data"`); its contents are sample data. Remove `example`.
2. **Fill:** `venture`, `kind` ("Draft 0" or "בריף", the screen brief), `updated` (DD.MM.YYYY), `brief` (link), `frame`, `service` (`name`, `agent`, `owner`, `mark`, `address`), `actors` (with device), `path`, `start`, `screens`, and **`design`**: `concept` holds the visual thesis, and `css` holds the token overrides and component styling.
3. **Only through the data block.** Do not edit the template's CSS or JS, the frame, the presenter panel or the navigation. **Every `design.css` selector starts with `.vw`.** The template's tokens stay IGDS; creative values go into new `--x-*` variables, and `@keyframes` and `@property` names start with `x-` ([visual-craft.md §2](visual-craft.md), [02 §9](02-visual-direction.md)). The system part of `design.css` stays small: fix only what the numbers check (§4) measures as wrong. Custom moments use `html` blocks: HTML and SVG only, **no script, no external images**, `x-` class names, `data-to="A3"` to navigate, `data-back` to go back. Use building blocks first; `html` is for one or two bold moments, not for every screen.
4. **Content is 1:1 with the screen brief:** the same screen codes, `path`, actions and components; the team's wording verbatim. **A `[X]` that is a data value** (a quantity, price, percentage, name, date) **gets a plausible sample value** from the service's world, with "הנתונים לדוגמה" once per screen, and is listed in the log (section 13); **a `[X]` that is text the team must write stays a quiet `[X]`** ([visual-craft.md §1](visual-craft.md)). A prefilled field looks editable: the value inside, and "מולא אוטומטית · אפשר לשנות" (filled automatically, can be changed) below. The design adds **no** screen, action or component.
4a. **Responsive pairs** ([product-types.md](product-types.md), "רספונסיבי"): when an actor needs both devices, the core-moment screens also appear in the second device, with a suffixed code (`A2-נייד`), outside `path`. This is the same decision on another device, not a new screen. **Everything that opens** (a toast, a dialog, a drawer, a menu) opens inside the device frame.
5. **States are screens.** Map the log's state model (section 10, [03 §3](03-conversational-visual-ui.md)) to screen codes. Transitions are `to` (and `data-to`), or `auto: { to, after }` for working states. A lock screen with `push` shows proactive messages. `status` says what the agent is doing.
6. **"Every control works" in T1:**
   - every element that looks interactive on a `path` screen has a `to` to an existing screen;
   - a control the brief specifies but gives no destination **cannot be removed** (content is fixed). Give it a `to` to the existing screen the brief intends. Or, if it is deliberately unavailable, express that with the existing blocks: a `card` without `to`, with a badge saying when it becomes available, or a `notice` with the reason. Otherwise report it as a **gap** ("control without destination", screen, which control);
   - a gap on the hero journey is **P0**; elsewhere it is **P2**.
7. **Recovery states come from the content, never invented.** The MVP agent's task 5 maps at least one recovery state on the path when the content already has one: a state of a selected component (an upload "צריך תיקון", needs fixing) or the scenario's `handoff`. It becomes its own screen in the brief, or a state inside an existing screen (an `upload` with `state: "fix"`, a `notice`). **What the content does not have is not invented.** List it as a gap for the team, with the proposed screen ("A5e: the unreadable upload, from scenario 3").
8. **Zero template warnings:** no `to` or `data-to` pointing to a missing screen, no code in `path` without a screen, valid JSON.
9. **Identity:** service name, mark letter, "אב-טיפוס" (prototype). No emblem, no gov.il logo or URL ([04 §3](04-gov-il-design-system.md)).

### T2: a functional code prototype

1. **Preserve the existing stack.** Read `package.json` and the framework conventions, existing components, tokens and styles. Use the project's design-system components where they exist. **Add no dependency** without the user's approval.
2. **No stack:** a single self-contained `index.html` with plain CSS (custom properties from [04 §2](04-gov-il-design-system.md)) and plain JavaScript. No build step, no CDN scripts. Fonts as in the template.
3. **The architecture** ([03 §2](03-conversational-visual-ui.md)): one `state` object; a pure `reduce(state, event)`; `dispatch(event)` → reduce → `render()`; the conversation and the workspace are both rendered from the state; a scenario script (the hero and recovery journeys) with an intent matcher plus a fallback; simulated latency with status; a component registry (the fixed vocabulary). No network calls, no analytics, no real AI unless authorized.
4. **Demo controls:** reset, jump to the core moment, and a scenario switch (`?scenario=hero|recovery`), kept outside the product UI or behind an obvious presenter toggle.
5. **Run locally:** open the file, or serve the folder with `python3 -m http.server 8765 --bind 127.0.0.1`. Stop any server you started, by its process id, when done.

## §2 Build vertical slices

1. **Slice 1, the hero journey, end to end:** start → first success moment → core moment → completion. It must be fully clickable and stateful before anything else is polished.
2. **Slice 2, the recovery or alternative journey** from the brief.
3. **Slice 3, correction:** edit an earlier answer from the summary or the workspace, and see the state recompute.
4. **Slice 4, the secondary journeys and the other actors** (for example the clerk's desktop view).

**Done for a slice:** every step runs; all its states are designed ([02 §10](02-visual-direction.md)); the conversation and the workspace agree after every event; the copy is real; no unwired control; the slice passes the quick self-check (§3).

**System first:** write the tokens, or `design.css` with its base component styles, before screen-specific styling. Fix inconsistencies at the narrowest correct level: token → component → instance.

## §3 Behavioural completeness

Every visible control **works**, is **explicitly disabled with a visible reason** ("זמין אחרי העלאת כל המסמכים", available after all documents are uploaded), or is **removed** (T2). T1 differs, as described in §1.

| Behaviour | Must exist | T1 expression |
|---|---|---|
| Navigation | Forward and back paths; the person always knows where they are | `to`, `data-back`, header `back`, `stepper` |
| State changes | Every action visibly changes the state | The next screen shows the changed state |
| User input | Typing, choosing, uploading, voice where relevant | `composer`, `choices`, `field`, `upload` |
| Validation | Inline, specific, with a fix | `field.error`, `upload` (`fix`, `wrong`) |
| Loading | What is happening; skeleton or status | `status`, `auto` |
| Error handling | What failed, and how to fix it; input kept | `notice` (error tone), the error screen |
| Recovery | A path back to the journey ([03 §7](03-conversational-visual-ui.md)) | Recovery screens from the brief |
| Confirmation | Consequential actions confirmed ([03 §8](03-conversational-visual-ui.md)) | `confirm` plus `button` |
| Editing | Earlier answers editable; dependent steps flagged | `confirm` (`editable`), `summary` rows with `to` |
| Completion | Outcome, next steps, receipt, simulation label | The completion screen |
| Reset and demo | Start over; jump to the core moment | The template's presenter panel (Home, the arrow keys, `#A3`) |

**Quick self-check before browser verification:** search for `to`/`data-to` targets that don't exist; buttons with no handler (T2); "Lorem", "TODO", "טקסט", "placeholder"; a `[X]` left where a data value belongs; console errors; hard-coded `left`/`right` for layout (T2); images without `alt`.

## §4 Browser verification

### Pick the tool, in this order

1. **Playwright MCP**, if its `browser_*` tools are present in this session and the user allows browser use. Useful tools: `browser_navigate`, `browser_resize`, `browser_take_screenshot`, `browser_snapshot` (the accessibility tree: names, roles, focus), `browser_click`, `browser_type`, `browser_press_key`, `browser_console_messages`, `browser_evaluate`, `browser_emulate_media` (reduced motion). If it refuses `file://` URLs, serve the folder locally (§1, T2, step 5).
2. **Another browser tool already in the session.** If it drives the person's own browser, ask first. Work in a new tab and open only the local prototype.
3. **[html-preview.sh](../../tools/html-preview.sh)**: headless screenshots at a given width, **with no interaction**. For a specific T1 screen, pass `Prototype.html#A3`. A screen with `auto` advances by itself after a few seconds, so its capture may show the next screen. Interaction (journeys, keyboard) is then **not verified**: write the manual checklist.
4. **None available:** **visual verification is incomplete.** Say so in the review and the report, and write the manual checklist (below) for the person to run.

**Never install** a browser tool or MCP server yourself. If verification is weak because none is available, recommend one in the report ([README.md](../README.md)).

### Viewports

| Target | Viewports |
|---|---|
| T2 | Desktop **1440×900** · tablet **768×1024** · mobile **390×844** · plus a reflow check at **320 px** width |
| T1 | The presenter page at **1920×1080** and **1366×768** (the playbook's existing check), plus **1440×900**. Each actor's device frame renders correctly (iPhone, desktop, tablet). The device sizes are fixed by the template; check the content inside each frame. |

### What to capture and run

- **Screenshots** of every key screen and state: the start, the first success, the core moment, the working state, an error or recovery state, an edited summary, and completion, at each viewport. Name them `NN-<screen-or-state>-<viewport>.png`. **Keep them in a scratch or temporary folder; never commit them.** The review cites them by name.
- **Journeys, executed for real:** the hero, recovery and correction journeys, by clicks **and** by keyboard. Log each step as action → expected → observed → pass or fail.
- **Checks:**
  - RTL order and mirrored icons; bidi islands (numbers, dates, fractions, English);
  - wrapping and overflow (`document.documentElement.scrollWidth > innerWidth` means horizontal overflow; also check for elements wider than their container);
  - alignment to the grid; type scale (count the distinct sizes);
  - contrast on the real backgrounds (compute it from the computed styles);
  - focus visible and never obscured; tab order; Esc, Enter and Space;
  - feedback on every press; status announcements (look for `role="status"` and `role="log"` in the snapshot);
  - reduced motion (emulate `prefers-reduced-motion: reduce`, then re-check the core moment);
  - console errors and warnings; the template's warning box (T1);
  - **the numbers check** on every screen, in its device ([visual-craft.md §5](visual-craft.md)): sizes, the display number, the primary button in IGDS blue, the non-blue share, tap areas, horizontal scrolling;
  - **the character range** of every variable text ([visual-craft.md §6](visual-craft.md)), recorded in the log (section 14);
  - **every action that opens something**, triggered: it opens inside the device;
  - **screenshots after motion ends**: wait for the transition or the count, or capture with reduced motion. An empty chart or a number mid-count is re-captured.

### The manual checklist, when no browser tool is available

Write it into the review for the person to run:
1. Open the file in Chrome or Edge at full screen.
2. Click through the hero journey, then the recovery journey.
3. Press Tab through each screen: is focus visible, and in a logical order?
4. Narrow the window to about 390 px: is there horizontal scrolling? Is any text cut off?
5. Turn on "reduce motion" in the operating system and repeat the core moment.
6. Check the numbers and dates in Hebrew lines: are any reversed?
7. Open the developer console: are there red errors?
8. T1: is the warning box at the top of the side panel empty?

## §5 Critique as an independent senior designer

**Independence.** The reviewer judges **rendered evidence**, not the builder's intentions. If a sub-agent tool exists and you may use it, hand the critique to a **fresh agent** with only: the screenshots, the design decisions log, this section, [02 §12 and §14](02-visual-direction.md), [03 §6](03-conversational-visual-ui.md), [04 §3](04-gov-il-design-system.md), and the checklists named in lens 6.  Do not include your build notes. Otherwise critique inline, and label the review "single-context critique".

**Inputs to the critique:** the screenshots, the journey log, the console output, the accessibility snapshot, and the log's acceptance criteria (section 12).

**Run these lenses:**
1. **The three-second test, per screen:** is it clear what the screen is and what to do? Is the most prominent thing the most important?
2. **The log:** does the build express the visual thesis and the selected concept? Is the core moment the strongest moment? Is every acceptance criterion met? Could another service's name be swapped in with the design still fitting? If so, it is generic.
3. **Usability heuristics**, a quick pass over Nielsen's ten:
   - visibility of system status;
   - match with the real world;
   - user control and freedom;
   - consistency and standards;
   - error prevention;
   - recognition over recall;
   - flexibility and efficiency;
   - aesthetic and minimalist design;
   - help users recover from errors;
   - help and documentation.

   **Cognitive load:** at most four options at any decision point; nothing to remember from a previous screen.
4. **Human-AI:** the eleven rules in [03 §6](03-conversational-visual-ui.md), and the honesty of the simulation ([03 §10](03-conversational-visual-ui.md)).
5. **Anti-patterns:** [02 §12](02-visual-direction.md), the generic and the timid.
6. **Government constraints and the design system:** [04 §3](04-gov-il-design-system.md); the IGDS review rubric, 1–5 each: hierarchy, density and balance, forms, navigation, feedback, fidelity to IGDS ([product-types.md](product-types.md), "לכל הסוגים"); each screen against its product type's skeleton and common mistakes ([product-types.md](product-types.md)); the checklists in [accessibility.md](accessibility.md), [rtl.md](rtl.md) and [ux-rules.md](ux-rules.md) (CRITICAL and HIGH).
7. **A persona walk-through:** walk the hero journey **as the persona**, on their device, at their literacy, under their stress. Where would they hesitate, mistype, or call for help?
8. **Playbook flow:** also the ten studio-critique questions in [עיצוב ה-Prototype](../../../04-AI/פרומפטים/עיצוב-ה-Prototype.md), and three more (Koral): **where is the bold moment?** · **is there an `X` where a data value belongs?** · **on each screen, is the primary action this screen's task?**
9. **Creativity:** the creativity check in [02 §14](02-visual-direction.md): the story, screenshot, swap, novelty, DNA and DS tests. **A missing bold moment, or an Aha that does not land, is at least P1**: the core moment is reworked from [02 §5](02-visual-direction.md), at least once even in a timed step.

**Report each defect separately.** Never bundle them.

| ID | Severity | Lens | Location (screen or state · viewport) | Evidence | What is wrong | Fix |
|---|---|---|---|---|---|---|
| D1 | P0 | Behaviour | A4 · 390 | `04-a4-390.png` | "המשך" (continue) leads nowhere | `to: "A5"` |

**Severity** (adapted from Impeccable):
- **P0**: blocks the task, or is a completion-gate blocker ([SKILL.md §7](../SKILL.md)).
- **P1**: major difficulty or confusion. **If a person would call for help, it is at least P1.**
- **P2**: an annoyance with a workaround.
- **P3**: polish.

## §6 Fix, and verify again

1. **Triage order** (adapted from Impeccable `polish`):
   1. broken or blocked tasks, misleading state, inaccessible paths;
   2. missing states (loading, empty, error, success, disabled);
   3. flow, hierarchy, responsive behaviour and design-system drift;
   4. visual and motion inconsistencies;
   5. code and asset cleanup.

   Don't perfect one corner while the rest is below the bar.
2. **Fix at the narrowest correct level:** a missing token, a component that should be shared, or a local defect.
3. **Re-capture the same screenshots** at the same viewports, **and re-run the journeys.** A fix that wasn't re-verified is reported as "not verified".
4. **Loop budget:** in a timed step, at least one full loop; elsewhere, until the target is met or three loops are done. Then report what remains, honestly. **Blockers are always fixed before hand-over** ([SKILL.md §7](../SKILL.md)).
5. **Refinement preserves.** Polishing keeps the visual world. If the concept itself fails, say so, and recommend a redesign; don't smuggle one in.

## §7 The quality scorecard

**An internal quality target, not an official standard.** Score each category from 0 to 5 **from evidence only**, and cite the evidence (screenshots, journey log lines, snapshot findings).

| # | Category | Weight | 5: exceptional | 4: strong (the minimum) | 3: acceptable but below the bar | 0–2 |
|---|---|---|---|---|---|---|
| 1 | Product experience and value proposition | 20 | The hero journey visibly removes the evidenced main friction; the first success comes fast; the core moment is unmistakable; every screen serves the job | Clear value with a coherent journey; minor detours | Works, but the value is felt late or the flow is generic | A feature tour or unclear purpose (0 = no coherent journey) |
| 2 | Interaction innovation | 20 | **An Aha at the core moment** ([02 §3](02-visual-direction.md)): a transformation the persona witnesses that wasn't possible before; conversation and components on shared state, each where it is strongest; proactive, prefill, or AI-drafts-human-approves used meaningfully | Clearly beyond forms, with one strong novel moment | A chat skin over a standard flow, or forms beside a chat | Standard forms or a text-only chatbot |
| 3 | Visual design and craftsmanship | 20 | A distinctive thesis visible on every screen; **bold moments that pass the screenshot and DS tests** ([02 §14](02-visual-direction.md)); every value visibly expressed; a consistent IGDS system; precise type, spacing and alignment; passes the numbers check | Coherent and polished, with one bold moment that lands; minor inconsistencies | Clean but timid, generic or template-looking; no bold moment | Inconsistent, cluttered or broken layouts |
| 4 | Government brand and trust | 15 | Recognizably governmental through the IGDS base; semantic colours intact; IGDS components by name; AI labelled, sources shown, route to a person; privacy-minimal; simulation labelled | Minor gaps in labelling or component fidelity | Identity weak, or trust cues partial | Prohibited marks, or misleading claims (a **blocker**) |
| 5 | Functional and behavioural completeness | 15 | The hero, recovery and correction journeys all run; every control works; all states are designed; reset works | All journeys run; one minor state or control missing | The hero journey runs, but recovery or correction is partial | Dead ends (hero broken = **blocker**) |
| 6 | Accessibility, RTL and responsiveness | 10 | Fully keyboard operable; names and roles; contrast passes; focus visible; reduced motion; bidi correct; designed per viewport | Minor issues off the core path | Several issues, but the core is operable | Core inaccessible (a **blocker**) |

**Total** = Σ (score ÷ 5 × weight), out of 100.

**Target:** at least 85 **and** at least 4 in every category. All 4s give 80, so reaching the target needs genuine 5s.

**Blockers** ([SKILL.md §7](../SKILL.md)) fail the prototype regardless of score.

**Not assessed:** categories 3, 5 and 6 need rendered evidence. Without browser verification, mark them "not assessed", report **no total**, and set the status to **incomplete**.

**No inflation.** A 5 needs specific evidence for each element of its description. When unsure between two scores, give the lower one and say what would earn the higher.

## §8 `prototype-review.md`: the template

```markdown
# Prototype review: [service name]
> נוצר ע"י: gov-prototype — [mode] · [date] · מקורות: [brief, prototype path, files read]
> **Status:** complete ✓ / not complete — [why] · **Score:** [NN]/100 / incomplete (no browser verification) · **Blockers:** none / [list]

## 1. Build and test results
Target (T1/T2) · files · how it was run · self-check results (unwired controls, template warnings, console)

## 2. Browser verification
Tool used · viewports · journeys executed (table: step · expected · observed · pass/fail) · checks (RTL, overflow, contrast, keyboard, reduced motion) with results · the numbers check per screen (visual-craft §5) · pop-ups inside the device
— or: **Visual verification incomplete — no browser tool available.** Manual checks required: [checklist]

## 3. Screenshot references
| File | Screen/state | Viewport | What it shows | (where kept — not in the repo)

## 4. Design critique
Overall impression · what works (2–3) · findings by lens · critique method (independent agent / single-context)

## 5. Identified defects
| ID | Severity | Lens | Location | Evidence | What is wrong | Fix |

## 6. Applied improvements
| Defect | Change | Re-verified (screenshot / journey step) |

## 7. Remaining issues
Open defects with severity, and why they remain (time, needs a team decision, gap in the screen brief)

## 8. Quality scorecard
| Category | Weight | Score | Evidence | What would raise it |
Total · target met? · blockers

## 9. Known limitations
Template or stack limits · unverified tokens and brand items (provisional decisions) · untested devices

## 10. Demonstration instructions
Start state · click and phrase script · what to point out · the core moment · reset

## 11. Simulation boundaries
What is scripted · what data is synthetic · what is not real (no submission, no decision) · what a real version would need

## 12. Conflicts and open decisions
Conflicts with playbook rules (and which source won) · gaps for the team (screens, controls without destination, deviations)
```

## §9 Done means

- Every slice in the log's build plan is built.
- The journeys were executed in a browser, or verification is explicitly incomplete with a manual checklist.
- The critique was run and the defects triaged.
- There are no blockers.
- The scorecard is evidence-based, and the target is met or the gap is explained.
- The review is written.

Code that compiles, or a page that renders, is **not** done.
