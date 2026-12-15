# Integrating gov-prototype into the accelerator workflow

> Source: Ariel's directive, 2026-12-15, not in the repo (integrate into planning, implementation and final review; preserve the existing workflows) · Ariel's decision the same day, not in the repo: "תחליט לבד לפי מה שהכי נכון לנו" (decide on your own, by what is best for us). **The day's flow must not change.** In the lunch break of the same day, a **full and final** Prototype is built, with no interim or partial versions.
> **Status: applied on 2026-12-15, on branch `ariel/gov-prototype-kit`.** The decisions are in §3 and the changes in §4. Not yet run in a venture (§7).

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
| D3 | The new files | `רפרנס-מנחה/Prototype-בריף-עיצוב.md` and `רפרנס-מנחה/Prototype-סקירה.md`: **working files, Markdown only, no HTML and no publishing.** That is the single exception to "every MD gets HTML and an Artifact". The structure lives in the kit; there is no new template in `02-תוצרים-וטמפלטים/`. In chat, one quality line. | Nothing new for the mentors to open or share. The team's and the designer's deliverables stay the same. |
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
