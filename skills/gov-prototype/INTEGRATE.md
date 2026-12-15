# Integrating gov-prototype into the accelerator workflow

> Source: Ariel's directive, 2026-12-15, not in the repo. The directive says to integrate the kit into planning, implementation and final review, to preserve the existing workflows, and **not to modify existing workflow files until this plan is approved**. The inventory below was taken on branch `ariel/gov-prototype-kit`, from `main` at `b276ed8`.
> **Status: a proposal. Nothing below has been applied.** The only new files are this kit (`skills/gov-prototype/`) and three short pointer files (`.claude/`, `.kiro/` and `.agent/skills/gov-prototype/SKILL.md`). Each change needs approval. Decisions D1–D8 (§5) come first.

## 1. What exists today

The Prototype lives entirely in **Day 5**. No other day, agent or prompt builds one. The Day 3 concept video and the questionnaire HTML are different deliverables.

| File | Role today | What matters for the kit |
|---|---|---|
| [01-ימים/05-Design-Sprint/סקירה.md](../../01-ימים/05-Design-Sprint/סקירה.md) | The day's schedule | **12:30–13:15**: the Draft 0 brief and the Prototype are built during lunch, and the technology mentor checks them. **16:30**: the team presents the designer's work or the Prototype. |
| [תהליכים/5-Draft-0-Wireframes.md](../../01-ימים/05-Design-Sprint/תהליכים/5-Draft-0-Wireframes.md) | Invokes MVP task 5. Holds the I/O paths and red flags. | Outputs `Draft-0-Wireframes.md`/`.html` and `Prototype.html`. Red flags: a Prototype that doesn't run, looks like a sketch, is forms-only or dry, or is generic. |
| [תהליכים/6-סבב-דיונים-והחלטות.md](../../01-ימים/05-Design-Sprint/תהליכים/6-סבב-דיונים-והחלטות.md) | The decisions log | No Prototype build. Unchanged. |
| [תהליכים/7-בריף-מסכים.md](../../01-ימים/05-Design-Sprint/תהליכים/7-בריף-מסכים.md) | Invokes MVP task 6, part B | The Prototype is updated in the same run. "מוכן לעיצוב" (ready for design) requires that the Prototype matches the brief and runs. |
| [04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md](../../04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md) | **The practice.** One agent, six tasks. | The knowledge table loads the prompt for tasks 5–6. Task 5 step 8 carries the Prototype rules. Task 6 steps 4 and 7 cover the update and the readiness check. Also: the red flags, the HTML and Artifact rules, the chat format (בוצע · סטטוס · חסר · הבא: done · status · missing · next), and two commit points a day. |
| [04-AI/פרומפטים/עיצוב-ה-Prototype.md](../../04-AI/פרומפטים/עיצוב-ה-Prototype.md) | The studio-level design prompt (Ariel, 2026-12-02) | Conversation with decisive priority; illustrations; IGDS as the base; concept → system → boldness → screen by screen → **studio critique** (10 questions); generic tells; boundaries; template mapping. **It overlaps heavily with kit files 02, 03 and 05.** |
| [03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md](../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md) | The IGDS reference | The component catalogue. Tokens are "טרם נכתב" (not yet written). |
| [03-ידע/מתודות/בניית-המסכים.md](../../03-ידע/מתודות/בניית-המסכים.md) | The screens method | Draft 0 → round → brief, with the Prototype beside it |
| [02-תוצרים-וטמפלטים/Draft-0-Wireframes.md](../../02-תוצרים-וטמפלטים/Draft-0-Wireframes.md) · [בריף-מסכים.md](../../02-תוצרים-וטמפלטים/בריף-מסכים.md) | Deliverable templates | A "Prototype" section and its checks |
| [skills/tools/assets/mvp/prototype.html](../tools/assets/mvp/prototype.html) | The Prototype template (target T1) | Data-driven; `design` plus `html` blocks; a presenter panel; warnings for bad `to`; reduced motion; **one** `aria-live` region; **no** `role="log"` or `role="status"`; **no** disabled-with-reason state for content controls |
| [skills/tools/html-preview.sh](../tools/html-preview.sh) | Static headless screenshots | **File path only** (no `#A3`), one size per run, no interaction |
| [04-AI/עבודה-עם-הפלייבוק.md](../../04-AI/עבודה-עם-הפלייבוק.md) | The venture AI protocol | §3 "סקיל ייעודי" (dedicated skill) **replaces** protocol §4–6, so it is the wrong mechanism here. §6 covers visual outputs and publishing. |
| [01-ימים/05-Design-Sprint/מדריך-למנטור-יום-5.html](../../01-ימים/05-Design-Sprint/מדריך-למנטור-יום-5.html) | The published mentor guide | Avivit's page is the day's source of truth |
| [03-ידע/מתודות/Vibe-Coding.md](../../03-ידע/מתודות/Vibe-Coding.md) · [00-התוכנית/נוהל-פיתוח.md](../../00-התוכנית/נוהל-פיתוח.md) | The build phase | Building the real front end, with "Polish: mobile and desktop, AA accessibility". **Target T2.** |
| [02-תוצרים-וטמפלטים/מצגת-פיץ-וערכת-דמו.md](../../02-תוצרים-וטמפלטים/מצגת-פיץ-וערכת-דמו.md) | The Day 8 demo | "טרם נכתב" (not yet written) on what the demo relies on |
| [README.md](../../README.md) | The root map | The skills row lists `scan-sources`, `onboard-project` and `tools` |
| [.github/scripts/check_config_files.py](../../.github/scripts/check_config_files.py) | CI | Every `SKILL.md` needs frontmatter, with `name` equal to the folder name. The new files are built to pass. |

## 2. Principles of the integration

1. **The process owns the invocation, and the agent owns the practice.** The kit is a **practice library the MVP agent loads in tasks 5 and 6**, like a method in its knowledge table. It is not a new agent, not a "dedicated skill" that replaces the protocol, and not a direct command in ventures (the playbook has no direct agent runs, since 2026-10-28).
2. **Nothing in the content changes:** not the screens, wording, components, MVP question or scenarios. The kit changes how the Prototype is designed, built and verified.
3. **One rule, one place.** Where the kit and the prompt say the same thing, one of them links to the other (D1).
4. **Day 5 constraints win:** the lunch-break time budget, no questions in task 5, the chat format, and two commit points a day. The kit runs at **compressed** depth there.

## 3. Proposed changes, by workflow stage

Hebrew text in quotes is the proposed wording, to be refined at approval.

### 3.1 Planning (task 5, before the Prototype is built)

**P1, [MVP agent](../../04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md), "הידע" (the knowledge table):** add a row.
> `| [gov-prototype](../../skills/gov-prototype/SKILL.md) — Skill | ערכת העיצוב ל-Prototype: מהתוצרים לחוויה, שלושה קונספטים, שיחה ורכיבים על מצב אחד, בנייה לפי התבנית, בדיקה בדפדפן, ביקורת וכרטיס ציונים | 5, 6 |`

Also add the kit to "כלים" (tools) in the "מבנה הפלטים" (output structure) line.

**P2, MVP agent, task 5, "טוען" (loads):**
> "בניית המסכים · `[עיצוב ה-Prototype](../פרומפטים/עיצוב-ה-Prototype.md)` — הפרומפט, במלואו · `[gov-prototype](../../skills/gov-prototype/SKILL.md)` **— SKILL.md, ובכל צעד הקבצים שהוא טוען**."

**P3, MVP agent, task 5 step 8:** open with the kit's planning steps. The existing bullets stay.
> "8. **ה-Prototype — דף נפרד, באותה ריצה, לפי `[gov-prototype](../../skills/gov-prototype/SKILL.md)`: מצב `all`, עומק מקוצר, יעד T1 (התבנית). בלי שאלות.**
> - **תכנון (צעדים 1–6 בערכה):** בריף עיצוב קצר ב-`רפרנס-מנחה/Prototype-בריף-עיצוב.md` — שלושה קונספטים בטבלה, הנבחר ולמה, רעיון העיצוב, מודל המצבים ומסע התאוששות. הקונספט שנבחר — ב"מה פתוח", כדי שהצוות יאשר. מסך שהחוויה צריכה ואין בבריף — פער ב"מה פתוח"; לא ממציאים מסך."

### 3.2 Implementation (task 5 and task 6)

**I1, MVP agent, task 5 step 8:** the existing bullets stay as the Day 5 content rules: the same screens, `path`, device frame, studio design per the prompt, content, `note` per screen, the AI moments, conversation first, illustrations, no emblem. Add one bullet:
> "- **בנייה (צעד 7 בערכה):** בפרוסות — המסלול המרכזי מקצה לקצה, ואז ההתאוששות. כל פעולה במסלול עם `to`; פקד בלי יעד בבריף — פער, לא מוחק ולא ממציא."

**I2, MVP agent, task 6 step 4:** add:
> "ה-Prototype — לפי gov-prototype, מצב `build` ואחריו `review`, עם בריף העיצוב הקיים: המסכים שהשתנו, באותה שפה עיצובית. בריף העיצוב ומסמך הסקירה מתעדכנים."

### 3.3 Final review (task 5 and task 6)

**R1, MVP agent, task 5 step 8:** replace the last bullet, which currently reads "בדוק ב-html-preview ברוחב 1920 וב-1366… ועבור על ביקורת הסטודיו…", with:
> "- **בדיקה, ביקורת ותיקון (צעדים 8–10 בערכה):** בדפדפן — בכלי הזמין — במסלול ובהתאוששות, ברוחב 1920, 1366 ו-1440; ביקורת — כולל עשר שאלות ביקורת הסטודיו מהפרומפט; תיקון וצילום חוזר — לולאה אחת לפחות. **מסמך סקירה** — `רפרנס-מנחה/Prototype-סקירה.md`, עם הציון והחוסמים. **חוסם — לא מוסרים**, ואומרים ב"חסר". אין כלי דפדפן — "בדיקה ויזואלית לא הושלמה", והרשימה הידנית למנטור הטכנולוגי. **פרסם כ-Claude Artifact.**"

**R2, MVP agent, task 6 step 7 (the readiness check):** add:
> "- סקירת ה-Prototype עודכנה — בלי חוסמים, והציון מדווח."

**Proposal:** a score below 85 **does not** block "מוכן לעיצוב" (ready for design). It is reported under "חסר / להכרעה" (missing or to decide). Blockers do block. → **D6**

**R3, MVP agent, the task 5 and task 6 messages:** one line under "סטטוס" (status):
> "**איכות ה-Prototype:** [NN]/100 — או: בדיקה בדפדפן לא בוצעה · חוסמים: אין / [מה]."

**R4, MVP agent, "נורות אזהרה" (red flags):** add:
> "- **Prototype בלי סקירה** — נמסר בלי בדיקה בדפדפן, או עם ציון בלי ראיות. gov-prototype, צעדים 8–10."
> "- **מסך שהומצא כדי להשלים חוויה** — מסך התאוששות או שגיאה שאין בבריף. פער ב"מה פתוח"."

**R5, MVP agent, "איפה נכתב" (where it is written):** add `רפרנס-מנחה/Prototype-בריף-עיצוב.md` and `רפרנס-מנחה/Prototype-סקירה.md` (the names are pending D3).

### 3.4 The process files: invocation only

**S1, [5-Draft-0-Wireframes.md](../../01-ימים/05-Design-Sprint/תהליכים/5-Draft-0-Wireframes.md):**
- §ד, outputs: add the two files above.
- §ג, stage B: the technology mentor glances at the review's blockers line.
- §ו: add a red flag, "Prototype נמסר עם חוסם בסקירה" (a Prototype handed over with a blocker in its review).

**S2, [7-בריף-מסכים.md](../../01-ימים/05-Design-Sprint/תהליכים/7-בריף-מסכים.md):**
- §ב, "מוכן לעיצוב": add "סקירת ה-Prototype — בלי חוסמים".
- §ד: add the review file as an output.

### 3.5 Deliverable templates

**T1, [Draft-0-Wireframes.md](../../02-תוצרים-וטמפלטים/Draft-0-Wireframes.md) and [בריף-מסכים.md](../../02-תוצרים-וטמפלטים/בריף-מסכים.md), the "Prototype" section:** add the line
> "**איכות:** [ציון] · [קישור לסקירה]"

and, in the context for the designer, the visual thesis (`design.concept`) and the selected concept in one line each.

### 3.6 The design prompt: one rule, one place (D1)

**[עיצוב-ה-Prototype.md](../../04-AI/פרומפטים/עיצוב-ה-Prototype.md)** has three options:

- **Option 1 (recommended): the prompt becomes the Day 5 creative brief (*what* we want), and the kit is the method (*how* to do it and prove it).** Keep in the prompt:
  - the header (sources, scope, inputs and outputs, boundaries);
  - Ariel's decisions: conversation priority, illustrations, IGDS plus freedom, studio level, the examples;
  - the ten studio-critique questions;
  - "איך זה נכנס לתבנית" (how it goes into the template).

  Replace with links to the kit:
  - the mechanics in "2. מערכת, לא מסכים" (system, not screens) → [02 §2](references/02-visual-direction.md);
  - "מה מסגיר עיצוב גנרי" (what gives away generic design) → [02 §8](references/02-visual-direction.md), keeping the prompt's own items by moving them there;
  - the a11y and RTL list in "הגבולות" (the boundaries) → [04 §5–§6](references/04-gov-il-design-system.md).
- **Option 2:** fold the prompt into the kit and leave a pointer. Fewer files, but Ariel's Hebrew decisions move into English files.
- **Option 3:** leave the prompt untouched. The fastest, but the duplication stays and will drift.

### 3.7 Template and tool changes (rule 4 candidates: a team decision)

| # | File | Change | Why |
|---|---|---|---|
| C1 | `prototype.html` | `disabled: true` plus `reason` on `button`, `card` and `choices` items, shown as a disabled control with its reason | So that "every control works, is disabled with a reason, or is removed" holds without inventing screens or removing brief content |
| C2 | `prototype.html` | `role="log"` on the conversation body; `role="status"` on `status` blocks | WCAG 4.1.3; screen readers hear new messages and the agent's status |
| C3 | `prototype.html` | `simulated: true` on `confirm` and `button`, rendering "בסימולציה — לא נשלח לשום גוף" (simulated, nothing was sent to any body) consistently | Honest simulation at consequential moments ([04 §8](references/04-gov-il-design-system.md)) |
| C4 | `html-preview.sh` | Accept `file.html#A3`, and several widths in one run | Per-screen T1 screenshots without temporary copies |
| C5 | `מערכת-העיצוב-הממשלתית-IGDS.md` | Record the IGDS website's status (a JavaScript shell, 2026-12-15), and link to the kit's [04](references/04-gov-il-design-system.md) for RTL and accessibility engineering. Note the IS 5568 ↔ WCAG mapping as "טרם נכתב" (not yet written). | Keep the standard the single entry point for IGDS facts |

### 3.8 Wider reach: candidates for later, not now

- **Build phase** ([Vibe-Coding](../../03-ידע/מתודות/Vibe-Coding.md), [נוהל-פיתוח](../../00-התוכנית/נוהל-פיתוח.md)): the kit's **T2** as the UI practice for the real front end. Needs the IGDS code-library guidance first.
- **Day 8 demo** ([מצגת-פיץ-וערכת-דמו](../../02-תוצרים-וטמפלטים/מצגת-פיץ-וערכת-דמו.md)): use the review's "Demonstration instructions" and the reset flow as the demo base. That fills its "טרם נכתב".
- **Day 6 user test:** the Prototype plus its demonstration script as input. **Day 6 is frozen** (Ariel), so this is listed only.
- **Root [README.md](../../README.md):** add `gov-prototype` to the skills row. **[04-AI/סוכנים/README.md](../../04-AI/סוכנים/README.md):** one phrase in the MVP agent row. **The Day 5 mentor guide:** one line at 12:30–13:15. Republish only after merge, and coordinate with Avivit, whose page is the source of truth.

**Not proposed:** adding the kit to the "סקיל ייעודי" (dedicated skill) table in [עבודה-עם-הפלייבוק](../../04-AI/עבודה-עם-הפלייבוק.md) §3. That mechanism **replaces** the protocol's §4–6, and the kit must run **inside** the agent task.

## 4. Conflicts found, under rule 7 (left in place, awaiting a decision)

| # | The kit's spec says | The playbook says | Handled in the kit as | Decision |
|---|---|---|---|---|
| K1 | Every visible control works, is disabled with a reason, or is removed | The Prototype is 1:1 with the brief, and the design adds or removes nothing (task 5) | T1: an unwired control is a **gap**, P0 on the hero journey ([05 §1](references/05-build-and-polish.md)) | C1, D5 |
| K2 | At least one recovery or alternative journey | The screens come only from the MVP scenarios' steps (task 5 step 3) | Gap screens are listed, never invented | **D4** |
| K3 | Three concepts, a design brief, a full quality loop | 45 minutes of lunch, the mentor's check included; no questions | Compressed depth; the agent selects and marks it "פתוח" (open) | D2 |
| K4 | Viewports 1440×900, 768×1024, 390×844 | `html-preview` at 1920 and 1366 | T1: the presenter page at 1920, 1366 and 1440, plus the device frames; T2: the spec's viewports | Fine as is |
| K5 | WCAG 2.2 | The prompt cites IS 5568 as WCAG 2.1 AA | Internal bar 2.2 AA; the legal reference unchanged; the mapping unverified | C5 |
| K6 | Target size: none specified (WCAG 2.2 AA is 24×24) | 44×44 | Keep 44×44, which is stricter | Fine as is |
| K7 | One authoritative state, no fake chatbot | The template is a click-through of static screens | T1: a state model in the brief, screens as snapshots, a continuity table, the scripted composer disclosed in the review | C2, C3, D5 |
| K8 | A skill holding practice | Since 2026-10-15: `skills/` holds tools and assets; practice lives in agent files and methods | A practice library loaded by the agent (like the interim Day 1–2 skills) | **D7** |
| K9 | Instructions in English | The playbook is in Hebrew, with Hebrew file names (rule 1) | English instructions and file names (per the spec); a Hebrew README; Hebrew deliverable names | D3, D8 |

## 5. Decisions needed

- **D1: the prompt and the kit.** Option 1, 2 or 3 (§3.6). *Recommended: 1.*
- **D2: run the kit inside task 5 at compressed depth, during the lunch break?** Or run only steps 7–10 at 12:30, with the concept work (steps 1–6) moved into the background of task 4, as the component table already is. *Recommended:* try compressed in one test run and time it, before deciding.
- **D3: the names and places of the new files.** *Proposed:* `רפרנס-מנחה/Prototype-בריף-עיצוב.md` and `רפרנס-מנחה/Prototype-סקירה.md`. Mentors and the technology mentor see them; the designer gets the concept through the Draft 0 MD. Also: do they get templates in `02-תוצרים-וטמפלטים/`, or does the structure stay in the kit only? *Recommended: in the kit only*, with the agent linking to it.
- **D4: recovery screens in the brief.** Should task 5 add, for each MVP scenario, a recovery screen where its open questions or hand-off imply one? This changes the brief's content, so it is a team decision, checked against Avivit's page.
- **D5: template changes C1–C3.** Approve all, some, or none.
- **D6: does a score below 85 block "מוכן לעיצוב"?** *Recommended:* no. Only blockers block.
- **D7: the kit's home.** Keep it in `skills/` as a practice library, or fold it later into `03-ידע/` (methods) and `04-AI/` (prompt)? *Recommended:* keep it in `skills/` until after a test run, and decide in the planned cleanup pass.
- **D8: English instructions.** Keep them, or translate after the test run?

## 6. Rollout and verification

1. Decide D1–D8.
2. Apply the approved edits on this branch, or on a follow-up branch. Targeted section edits, not rewrites. **Ask before every commit.**
3. Run `python3 .github/scripts/check_config_files.py` and check that every link points to a file that exists.
4. **Test run:** in a test venture (with `/update-project-test` from the branch), run task 5. Time the Prototype part against the 12:30–13:15 window, and read the brief, the Prototype and the review against this kit.
5. Open a PR to `main`. After merge: republish the Day 5 mentor guide (with Avivit) and any changed template examples.
