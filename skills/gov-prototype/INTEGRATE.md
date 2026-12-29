# Integrating gov-prototype into the accelerator workflow

> Source: Ariel's directive, 2026-12-15, not in the repo (integrate into planning, implementation and final review; preserve the existing workflows) · Ariel's decision the same day, not in the repo: "תחליט לבד לפי מה שהכי נכון לנו" (decide on your own, by what is best for us). **The day's flow must not change.** In the lunch break of the same day, a **full and final** Prototype is built, with no interim or partial versions.
> **Status: applied on 2026-12-15, on branch `ariel/gov-prototype-kit` (merged as PR #66) · merged with Koral's design layer on 2026-12-29, on branch `ariel/prototype-design-process` (§8).** The decisions are in §3 and §8.2, the changes in §4 and §8.3. Not yet run in a venture (§7).

## 1. What exists: the Prototype touchpoints

The Prototype lives entirely in **Day 5**. No other day, agent or prompt builds one. The Day 3 concept video and the questionnaire HTML are different deliverables.

| File | Role | What matters for the kit |
|---|---|---|
| [01-ימים/05-Design-Sprint/סקירה.md](../../01-ימים/05-Design-Sprint/סקירה.md) | The day's schedule | **12:30–13:15**: the Draft 0 brief and the Prototype are built during lunch, and the technology mentor checks them. **16:30**: the team presents the designer's work or the Prototype. **Unchanged.** |
| [תהליכים/5-Draft-0-Wireframes.md](../../01-ימים/05-Design-Sprint/תהליכים/5-Draft-0-Wireframes.md) | Invokes MVP task 5 | Outputs and red flags |
| [תהליכים/7-בריף-מסכים.md](../../01-ימים/05-Design-Sprint/תהליכים/7-בריף-מסכים.md) | Invokes MVP task 6, part B | "מוכן לעיצוב" (ready for design) |
| [04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md](../../04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md) | **The practice.** One agent, six tasks. | Tasks 5 and 6 build and update the Prototype |
| [04-AI/פרומפטים/עיצוב-ה-Prototype.md](../../04-AI/פרומפטים/עיצוב-ה-Prototype.md) | The studio-level design prompt (Ariel, 2026-12-02) | **What** we want |
| [03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md](../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md) | The IGDS reference | The component catalogue; tokens not yet verified |
| [skills/tools/assets/mvp/prototype.html](../tools/assets/mvp/prototype.html) | The Prototype template (T1) | Data-driven; `design` plus `html` blocks |
| [skills/tools/html-preview.sh](../tools/html-preview.sh) | Static headless screenshots | Used for checks |
| [02-תוצרים-וטמפלטים/Draft-0-Wireframes.md](../../02-תוצרים-וטמפלטים/Draft-0-Wireframes.md) · [בריף-מסכים.md](../../02-תוצרים-וטמפלטים/בריף-מסכים.md) | Deliverable templates | **Unchanged**: the deliverables the team and the designer receive stay the same |
| [01-ימים/05-Design-Sprint/מדריך-למנטור-יום-5.html](../../01-ימים/05-Design-Sprint/מדריך-למנטור-יום-5.html) | The published mentor guide | **Unchanged**: no mentor step changed |

## 2. Principles

1. **The day's flow does not change.** The same times, steps, people, deliverables, messages and commit points. The kit changes **how** the agent designs, builds and checks the Prototype inside the existing run.
2. **In the break: full and final.** One run in task 5 builds the complete Prototype at final quality, with no interim or partial versions. Task 6 updates that final Prototype after the decisions round, as it always did.
3. **The process owns the invocation, and the agent owns the practice.** The MVP agent loads the kit in tasks 5 and 6, like a method in its knowledge table. It is not a new agent, not a "dedicated skill" (that mechanism would replace the protocol in [עבודה עם הפלייבוק](../../04-AI/עבודה-עם-הפלייבוק.md) §4–6), and not a direct command in ventures.
4. **Content doesn't change.** The screens, wording, components, MVP question and scenarios come from the team. The kit invents no screen.
5. **The prompt says *what*, and the kit says *how*.** On a conflict, the prompt wins.

## 3. Decisions (2026-12-15)

| # | Question | Decision | Why |
|---|---|---|---|
| D1 | The prompt and the kit | The prompt stays the Day 5 brief: Ariel's decisions, examples and the studio-critique questions. It gains a "how" row pointing to the kit, and its studio critique now runs inside the kit's steps 8–10. **The duplicated method text stays for now** and is listed for the planned cleanup pass (§6). | One authority per question, with no rewrite of a prompt written two weeks ago |
| D2 | Where the kit runs on Day 5 | **Inside task 5, in the break, in one run, full and final.** Nothing moves into task 4, and nothing is pre-built. A timed step shortens only the **paperwork**: concepts as a table, a short brief, a short review, at least one loop. The prototype is never shortened. | The day's flow is unchanged, and no interim versions are made |
| D3 | The new files **(the brief part superseded on 2026-12-29 by D11)** | `רפרנס-מנחה/Prototype-בריף-עיצוב.md` and `רפרנס-מנחה/Prototype-סקירה.md`: **working files, Markdown only, no HTML and no publishing.** That is the single exception to "every MD gets HTML and an Artifact". The structure lives in the kit; there is no new template in `02-תוצרים-וטמפלטים/`. In chat, one quality line. | Nothing new for the mentors to open or share. The team's and the designer's deliverables stay the same. |
| D4 | Recovery journey | Task 5 maps **at least one recovery state on the path, only from the content**: a state of a selected component (for example an upload with "צריך תיקון", needs fixing) or the scenario's `handoff`, either as a screen or as a state inside an existing screen. Nothing else is invented; anything beyond that goes to "מה פתוח" (what is open). | Satisfies the kit and the "don't invent interactions" rule |
| D5 | Template changes | **Only invisible accessibility:** the conversation is marked `role="log"` and `status` blocks `role="status"`. No new fields. A deliberately unavailable control and the "בסימולציה" (simulated) label are expressed with existing blocks (`card` plus a badge, `notice`, `confirm.note`). `html-preview.sh` accepts `Prototype.html#A3`. | The shared template stays stable during cycles. The rendered DOM was checked as identical apart from the roles (§7). |
| D6 | Does a score below 85 block "מוכן לעיצוב"? | **No.** It goes to "חסר / להכרעה" (missing or to decide). **Blockers are fixed in the same run;** a Prototype is never handed over with a blocker. | Full and final, without stalling the day on an internal number |
| D7 | Where the kit lives | `skills/gov-prototype/`, as a practice library the MVP agent loads, like the interim Day 1–2 skills. Revisit in the cleanup pass. | It reaches ventures through `.playbook/`, and the pointers serve Claude Code, Kiro and Antigravity |
| D8 | English instructions | Kept, as the kit spec asked. The README, the deliverable names and the wording the team sees are in Hebrew. | Agent-facing instructions; human-facing text stays Hebrew |

## 4. What changed

| File | Change |
|---|---|
| [04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md](../../04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md) | Source and status · a knowledge-table row for the kit (tasks 5 and 6) · tools line (`#A3`, where the brief and review structure lives) · "איפה נכתב" (where it is written): the two working files · the HTML-and-Artifact rule plus its exception for the two working files · the Prototype table row: "מלא וסופי" (full and final) · task 5 "טוען" (loads): the kit · **task 5 step 3:** at least one recovery state from the content · **task 5 step 8:** full and final; the kit's `all` mode on T1 with no questions; bullets for planning (steps 1–6), building (step 7), and checking, critique and fixing (steps 8–10) plus the review and blockers fixed in the same run; the existing Day 5 bullets unchanged · the task 5 message: a quality line · **task 6 step 4:** `build` then `review` · **task 6 step 7:** the review in the readiness check, with the score not blocking · the task 6 message: a quality line · red flags: no review, partial or interim, invented screen · implementation status |
| [01-ימים/05-Design-Sprint/תהליכים/5-Draft-0-Wireframes.md](../../01-ימים/05-Design-Sprint/תהליכים/5-Draft-0-Wireframes.md) | Source and status · principle: "מלא וסופי" (full and final) · §ד outputs: the two working files · red flag: partial Prototype, or a blocker in the review |
| [01-ימים/05-Design-Sprint/תהליכים/7-בריף-מסכים.md](../../01-ימים/05-Design-Sprint/תהליכים/7-בריף-מסכים.md) | Source and status · "מוכן לעיצוב": the review has no blockers · §ד outputs: the review, updated |
| [04-AI/פרומפטים/עיצוב-ה-Prototype.md](../../04-AI/פרומפטים/עיצוב-ה-Prototype.md) | Source and status · scope table: a "how" row pointing to the kit, with the prompt winning conflicts · §5: the studio critique runs inside the kit's steps 8–10, at 1920, 1366 and 1440, `#A3` |
| [03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md](../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md) | A link to the kit's engineering rules · "טרם נכתב" (not yet written) items: the IS 5568 ↔ WCAG mapping, and the IGDS website not being machine-readable |
| [skills/tools/assets/mvp/prototype.html](../tools/assets/mvp/prototype.html) | `role="log"` on the conversation (phone and desktop) and `role="status"` on `status` blocks. No visual change. |
| [skills/tools/html-preview.sh](../tools/html-preview.sh) | Accepts `file.html#A3` |
| [README.md](../../README.md) · [04-AI/סוכנים/README.md](../../04-AI/סוכנים/README.md) | `gov-prototype` in the skills row · the MVP agent row |
| This kit | SKILL.md §3 (timed steps; never partial), §6 (Day 5 file names, Markdown only), §7 (blockers fixed in the same run; the score doesn't block) · 01, 03, 05 and the README aligned |

**Not changed, on purpose:**
- the day's schedule ([סקירה](../../01-ימים/05-Design-Sprint/סקירה.md)) and the preparation;
- process 6;
- the deliverable templates;
- the Day 5 mentor guide;
- the venture template;
- [עבודה עם הפלייבוק](../../04-AI/עבודה-עם-הפלייבוק.md).

## 5. Conflicts found (rule 7), and how they were resolved

| # | The kit's spec says | The playbook says | Resolved as |
|---|---|---|---|
| K1 | Every control works, is disabled with a reason, or is removed | The Prototype is 1:1 with the brief | T1: wire it to the intended existing screen; express a deliberate unavailability with existing blocks; otherwise it is a gap (P0 on the hero journey) |
| K2 | A recovery journey | Screens come from the scenarios | D4: only from the content |
| K3 | Three concepts, a brief, a quality loop | 45 minutes; no questions | D2: shorter paperwork, never a shorter prototype; the agent selects and marks it "פתוח" (open) |
| K4 | Viewports 1440, 768 and 390 | 1920 and 1366 | T1: 1920, 1366 and 1440, plus the device frames; T2: the spec's viewports |
| K5 | WCAG 2.2 | The prompt cites IS 5568 as WCAG 2.1 AA | Internal bar 2.2 AA; the mapping is "טרם נכתב" (not yet written) in the IGDS standard |
| K6 | — (WCAG 2.2 AA requires 24×24) | 44×44 | 44×44 kept |
| K7 | One state; no fake chatbot | A click-through of static screens | A state model in the brief, screens as snapshots, the scripted composer disclosed in the review |
| K8 | A skill holding practice | `skills/` holds tools and assets (2026-10-15) | D7 |
| K9 | English instructions | Hebrew (rule 1) | D8 |

## 6. Left for later

**Candidates (rule 4):**
- the build phase ([Vibe-Coding](../../03-ידע/מתודות/Vibe-Coding.md), [נוהל-פיתוח](../../00-התוכנית/נוהל-פיתוח.md)): the kit's T2 for the real front end, after the IGDS code library is in the playbook;
- the Day 8 demo ([מצגת-פיץ-וערכת-דמו](../../02-תוצרים-וטמפלטים/מצגת-פיץ-וערכת-דמו.md)): the review's demonstration script as the demo base;
- the Day 6 user test (Day 6 is frozen);
- template fields for a disabled control with a reason, and a simulation label, if the existing blocks prove insufficient in a run.

**For the cleanup pass:**
- the duplication between the prompt and kit files 02, 03 and 05 (D1);
- the kit's home in `skills/` versus methods and prompts (D7).

## 7. Verification, and the next step

**Checked on 2026-12-15:**
- `check_config_files.py` passes;
- every relative link in the kit resolves;
- the template, rendered headless before and after the change: an identical DOM on screens A2, A4, A5, A7 and A8, apart from the new roles;
- `role="log"` present on conversation screens and `role="status"` on status blocks;
- `html-preview.sh` with `#A2` captures that screen, and a missing file still fails cleanly.

**Not yet:** a real Day 5 run. **Next:** a test run in a venture (through `/update-project-test` from the branch). Run task 5 in the break, and time the Prototype part against 12:30–13:15, the full and final version. Then a PR to `main`. After merge, nothing needs republishing, because no published page changed.

## 8. The merge with Koral's design layer (2026-12-29)

> Source: Ariel's directive, 2026-12-29, not in the repo: align the design guidelines; merge ours with Koral's from `skills/gov-labs-prototype-design`; take Koral's direction on the missing numbers (`[X]`); colour stays with the government design system, varied, allowing creativity, not the whole product in another colour, but combined where and how possible; make sure all guidelines are used, and merge and refine duplicates; propose how to get more inspired, creative, distinctive and bold designs, fitted to the product and the venture's goal, grounded in its values, vision and problem; check before creating whether desktop, mobile or both is needed, and ask the user if unclear; invest most in creativity and boldness: Aha moments and WOW. Koral's skill arrived as PR #78 (de3f51e, 2026-12-29), a candidate (rule 4), tested in rounds 3–5, and not wired to any agent.

### 8.1 What was duplicated, and what conflicted

Before the merge, three sources gave design instructions for the same moment (MVP tasks 5–6): the [prompt](../../04-AI/פרומפטים/עיצוב-ה-Prototype.md), this kit, and Koral's skill. Only the kit was loaded by the MVP agent, so Koral's tested rules were not used. They overlapped on the concept, colour, type, spacing, illustration, images, motion, RTL, accessibility and the check, and produced two design documents (the kit's design brief and Koral's design decisions log) recording the same decisions.

### 8.2 Decisions

| # | Question | Decision | Why |
|---|---|---|---|
| D9 | One skill or two | **One kit, `gov-prototype`.** Koral's reference files moved into `references/` (with their git history) and stay in Hebrew, as written: `product-types.md`, `visual-craft.md`, `rtl.md`, `accessibility.md`, `ux-rules.md`; her log template moved to `assets/`. Her `design-system.md` was merged into [04](references/04-gov-il-design-system.md); her SKILL.md flow was mapped onto the ten steps, and its triggers onto the kit's description. The folder `skills/gov-labs-prototype-design/` was removed. | One entry point that the MVP agent already loads; every rule in one place; Koral's tested rules now actually run |
| D10 | The missing numbers | **Koral's direction.** In the prototype, a `[X]` that is a data value gets a plausible sample value from the service's world, with "הנתונים לדוגמה" once per screen, listed in the log for the team to replace. A `[X]` that is text the team must write stays a quiet `[X]`. **In the screen brief, `[X]` stays `[X]`**: it is the team's content. Replaces "`[X]` נשאר `[X]`" in the prompt. | "שלא יהיה כתוב X, זה הזוי" (Koral, round 4); Ariel's decision |
| D11 | One design document | **The design decisions log** ([assets/design-decisions-log.md](assets/design-decisions-log.md)): Koral's log merged with the kit's design brief, 19 sections, planning (1–12) before the build and results (13–19) after. **Day 5: `תוצרים/יומן-החלטות-עיצוב.md`**, Koral's location, because the designer continues from it. It replaces `רפרנס-מנחה/Prototype-בריף-עיצוב.md`. The review stays in `רפרנס-מנחה/`. Both Markdown only, no HTML, no publishing. | The two documents recorded the same decisions; the designer needs one |
| D12 | Colour | **IGDS as it is**: the primary action, links, selection, focus and progress in IGDS blue; the template's tokens untouched. **On top:** the whole blue range (the template's blue ramp is the starting point without the IGDS package), and **one or two context colours where they mean something**: illustrations, icons, data visualization, the bold moment's zone, category markers, empty and success states; never buttons, screen backgrounds, chrome, running text, or next to a status. **Initial calibration:** about 10% of a screen, 20% on the bold-moment screen. Replaces the kit's and the prompt's "one service accent" (60-30-10, accent on the primary action) and Koral's "a touch, about 5%". | Ariel: stay with the DS, vary it, combine where and how possible, not the whole product in another colour; Koral: round 2's 30% accent turned the prototype green, and round 4's 5% read as "no creativity" |
| D13 | Type | **IGDS sizes per role and device** (Koral): nothing above 24 on mobile, 32 on desktop, KPI 40. **One display number** at the bold moment, class `x-display`: up to 48 on desktop, 32 on mobile. Replaces the prompt's "4–5 sizes, ratio 1.25–1.333" and "huge typography". **Initial calibration.** | Round 1 put 98 px on a phone; the prompt's bold number still earns one deliberate place |
| D14 | Devices | **A device gate before design** ([SKILL.md §4a](SKILL.md)): mobile, desktop or both, per actor; default responsive; one device only when the sources agree. **Unclear → one question.** On Day 5 the question is asked in **task 4**, in the message the team sees before the break, and answered with "שמרנו את הטבלה". Task 5 never asks; with no answer, responsive and "פתוח". In T1, the core-moment screens also appear on the second device (`A2-נייד`), outside `path`. | Ariel: don't miss it, ask if unclear; asking in task 4 keeps the day's flow and the no-questions break |
| D15 | Boldness | **A creativity engine**, rewritten [02](references/02-visual-direction.md) and new [07](references/07-signature-moments.md): the venture's DNA (with a visible design move per value, and a trace rule for every bold move); the Aha written as "before / now" and designed as a witnessed transformation; inspiration (the domain's world, three cross-domain mechanisms, one metaphor); three treatments of the core moment (safe, bold, unexpected); **one or two bold moments per journey, mandatory**; 14 signature moments as treatments of the brief's components; the creativity check (story, screenshot, swap, novelty, DNA, DS). **No bold moment is a must-fix**, like a blocker. Scorecard: 5 in interaction innovation needs an Aha; 5 in visual design needs bold moments that pass the screenshot and DS tests. Replaces "spend boldness in one place". | Ariel: more boldness, Aha and WOW, grounded in the venture; Koral: "I don't see creativity at work" |
| D16 | Accessibility bar | **IS 5568 is the legal frame; its WCAG mapping is not verified** (Skills IL: 2.0 AA with Israeli modifications; the prompt: 2.1 AA). **The internal bar is WCAG 2.2 AA plus the Israeli modifications**, with 44×44 targets. One checklist, in [accessibility.md](references/accessibility.md). | Strict under every reading; one place |
| D18 | A design canvas (Claude Design) | **A complement, as a pilot** ([02 §15](references/02-visual-direction.md)): the three core-moment treatments, both devices side by side, a style tile, "העיצוב חלש — תשפר", and the designer's refinement after the day. **The prototype stays the deliverable; not in a timed step;** offered in one line unless asked; private until shared. Saved in the venture's repo: the link in the log, the sources and the chosen artboards' exports under `תוצרים/claude-design/<name>/`, commits at fixed points. **No IGDS code packages uploaded or synced** without the owners' written approval; a design system there only from the CC BY 4.0 Figma file. | Ariel, 2026-12-29: implement the proposal. The canvas is strong where the template is weak (alternatives and devices side by side, editing by hand), but it has no version history, no documented RTL, and is not in every tool the playbook supports |
| D17 | Language | The kit's files stay in English (D8); Koral's files stay in Hebrew, as written; kit content merged into her files was written in Hebrew. | Each file in one language; no rewrite of tested text |

### 8.3 What changed

| File | Change |
|---|---|
| [SKILL.md](SKILL.md) | Rewritten around the merge: the description and triggers (Koral's included); seven roles; "העיצוב חלש — תשפר" and RTL/accessibility checks as modes; the device gate (§4a); steps 1–10 load Koral's files; the log replaces the brief; must-fix items; the designer's loop |
| [README.md](README.md) | Rewritten: two layers, how the kit makes bold designs, the device, the log |
| [01](references/01-product-to-experience.md) | Devices and DNA before step 3; the Aha in the journey; concepts fit product types; §6 is the log |
| [02](references/02-visual-direction.md) | **Rewritten as the creative direction** (§1–§14) |
| [03](references/03-conversational-visual-ui.md) | The screen skeleton from product types; the log instead of the brief |
| [04](references/04-gov-il-design-system.md) | Koral's design-system order, the IGDS package table, locked and flexible, IGDS-GAP, §2a (two conflicts); colour per D12; §5 and §6 moved to `rtl.md` and `accessibility.md` |
| [05](references/05-build-and-polish.md) | T1: tokens stay IGDS, `--x-*`, sample data, prefilled fields, responsive pairs, pop-ups inside the device; verification: the numbers check, the character range, screenshots after motion; critique: lens 6 with the IGDS rubric and checklists, lens 8 with Koral's three questions, **lens 9 creativity**; scorecard descriptors |
| [06](references/06-source-library.md) | Sources 14–17 (IGDS Early Access, ui-ux-pro-max, Skills IL) |
| [07](references/07-signature-moments.md) | **New:** signature moments |
| [02 §15](references/02-visual-direction.md) and its links ([SKILL.md](SKILL.md) step 4 and §6, the log's header and section 7, [04 §2](references/04-gov-il-design-system.md), [06](references/06-source-library.md) source 18, the README, the [IGDS standard](../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md)) | D18: the design-canvas pilot; the vendored IGDS kit on `feature/igds-code-library` and its licence status |
| [product-types.md](references/product-types.md) | "המכשיר" (new), the template's responsive pairs and pop-ups, T2 viewports |
| [visual-craft.md](references/visual-craft.md) | §1 the display number; sample data approved; §2 colour per D12; §4 points to 02 and 07; §5 the script and thresholds; §7 images and illustrations (new) |
| [rtl.md](references/rtl.md) · [accessibility.md](references/accessibility.md) · [ux-rules.md](references/ux-rules.md) | The kit's RTL rules and WCAG 2.2 checklist merged in; links |
| [assets/design-decisions-log.md](assets/design-decisions-log.md) | The merged template (D11) |
| [04-AI/פרומפטים/עיצוב-ה-Prototype.md](../../04-AI/פרומפטים/עיצוב-ה-Prototype.md) | A fourth principle, "נועז, ושל המיזם הזה"; colour, type, boldness, sample data, accessibility, RTL and the template's tokens per D10, D12, D13 and D16 |
| [04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md](../../04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md) | **Task 4: the device check and question**; task 5: the device from task 4, the log, sample data, two devices, creativity, the Aha line in the message; task 6: the log; the working-file exception; red flags (timid, `X`, colour, device) |
| Day 5 processes [4](../../01-ימים/05-Design-Sprint/תהליכים/4-רכיבים-לשאלת-MVP.md), [5](../../01-ימים/05-Design-Sprint/תהליכים/5-Draft-0-Wireframes.md), [7](../../01-ימים/05-Design-Sprint/תהליכים/7-בריף-מסכים.md) | 4: the device question before the break; 5: the device, the principle, the outputs, a "timid" red flag; 7: the outputs |
| [Day 5 overview](../../01-ימים/05-Design-Sprint/סקירה.md) | Stage 4's row: the device question, only when unclear, before the break. The times are unchanged. |
| [IGDS standard](../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md) | Pointers to the merged files; the IGDS package (local, no distribution licence); the accessibility mapping note |
| [prototype.html](../tools/assets/mvp/prototype.html) | **The header comment:** the tokens stay IGDS, `--x-*`; sample data instead of `[X]`. **The example data:** its five `[X]` durations became sample values (10 minutes, 14 working days, 4 hours, 6 days), so the model the agents read follows D10. No code or styling change. |
| [README.md](../../README.md) · [04-AI/סוכנים/README.md](../../04-AI/סוכנים/README.md) · the three pointers | The merge, in one line each; the description synced |

**Not changed:** the day's schedule and times; the deliverable templates; the Day 5 mentor guide (it does not describe task 4's message; the device question reaches the technology mentor through the agent's message); the template's code; the venture template.

### 8.4 Conflicts resolved (rule 7)

| # | One source says | Another says | Resolved as |
|---|---|---|---|
| K10 | Prompt: "`[X]` נשאר `[X]`" | Koral: sample data, not `X` | D10 |
| K11 | Kit and prompt: one service accent, on the primary action and the core moment | Koral: the primary action stays IGDS blue; context colour only a touch | D12 |
| K12 | Prompt: 4–5 sizes at a ratio; "huge typography" for one number | Koral: IGDS sizes per role and device | D13 |
| K13 | Prompt: redefine `--brand` and the tokens in `design.css` | Koral: never touch the template's tokens | The tokens stay IGDS; creative values in `--x-*` |
| K14 | Prompt: IS 5568 = WCAG 2.1 AA | Koral (Skills IL): WCAG 2.0 AA with Israeli modifications; kit: 2.2 AA internal | D16 |
| K15 | Kit: a progress fill tied to a number must not flip | Koral: a progress bar fills right to left in RTL | Koral: progress fills from the start side |
| K16 | Prompt: numbers, fractions, dates and phones `direction: ltr` | Koral: ₪ and dates through `Intl` `he-IL`, never forced LTR | Fractions, phones, IDs and codes LTR; amounts and dates through `he-IL` |
| K17 | Kit: working files in `רפרנס-מנחה/` | Koral: the log in `תוצרים/` | D11 |
| K18 | Template and prompt: no screen that is not in the brief | Koral: core-moment screens repeated on the second device | Same decision on another device, not a new screen; outside `path` |
| K19 | Kit: spacing scale up to 64 | IGDS scale 4–48 (Koral) | IGDS |
| K20 | Kit: "spend boldness in one place" | Prompt: 1–2 moments; Ariel: more boldness | One or two bold moments, mandatory (D15) |

### 8.5 Left for later, and proposals for the team

**To verify in the first run:** the colour calibration (10% / 20%) and the display number sizes (D12, D13); that the device question in task 4 is answered before the break; the time of task 5 with the longer creative step, against 12:30–13:15; **the design-canvas pilot (D18):** Hebrew and RTL on the canvas, and the scorecard with and without it.

**Proposals (team decisions, rule 4):**
- **A gallery of bold moments that worked:** after each cycle, the designer's refined signature moments go into [07](references/07-signature-moments.md) with a short description and, if allowed, a screenshot path. The strongest lever for inspiration is the team's own best work.
- **Template capabilities for boldness:** a device switch for a whole screen (Koral's proposal), a built-in transition between two screens (so a state change can animate), and a display-number block. Today the template is fixed (D5); each needs a decision.
- **The IGDS package in the playbook:** ask the national digital directorate for permission to include its agent rules, tokens and guideline cards. Without a distribution licence it stays local (04 §2a).
- **Generated imagery:** licensed photographs are the rule today ([visual-craft.md §7](references/visual-craft.md)). Generated illustrations or images would need a team decision on licensing and on how they are labelled.
- **For the cleanup pass:** the duplication between the prompt and 02 (the prompt keeps the "what"; 02 the "how") and the kit's home in `skills/` (D7).
