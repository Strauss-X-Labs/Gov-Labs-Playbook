---
name: gov-prototype
description: "Designs, builds and reviews bold, high-fidelity, interactive government web prototypes in Hebrew and RTL on the IGDS identity: grounded in the venture's values, vision and problem, with Aha moments and distinctive components, inside the government design system. Chat-first, not chat-only. Checks mobile, desktop or both before designing. Modes plan, build, review, all. Includes the IGDS design layer: product types, sizes, colour, RTL, accessibility, the numbers check and the design decisions log. Use for the Gov-Labs Prototype (Day 5, Prototype.html, MVP agent tasks 5-6), to upgrade or critique a prototype, or for Vibe Coding of screens. Triggers: Prototype, אב-טיפוס, עיצוב ה-Prototype, תעצב את ה-Prototype, Prototype מעוצב, פרוטוטייפ מעוצב, העיצוב חלש — תשפר, Hi-Fi, תעצב את המסכים, ב-Design System, ביקורת עיצוב, בדיקת RTL ונגישות של מסכים, gov-prototype."
---

# Gov Prototype: design, build and review government web prototypes

> Source: Ariel's directive, 2026-12-15, not in the repo (chat-first, not chat-only; the gov.il identity; the plan, build, review and all modes; the design-quality loop; the weighted scorecard). **Ariel's directive, 2026-12-29, not in the repo:** merge the kit with Koral's skill gov-labs-prototype-design into one set of guidelines, with no duplicates; Koral's direction on missing numbers (sample data instead of `X`); colour stays with the government design system, varied, with creativity, not the whole product in another colour; check mobile, desktop or both before creating, and ask if unclear; much more creativity and boldness, Aha moments and WOW. Koral's skill (her notes from rounds 1–5, 2026-12-03 to 2026-12-15, not in the repo) now lives in the Hebrew reference files below. The kit adapts the external sources in [references/06-source-library.md](references/06-source-library.md). Binding playbook decisions: [עיצוב ה-Prototype](../../04-AI/פרומפטים/עיצוב-ה-Prototype.md), [מערכת העיצוב הממשלתית (IGDS)](../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md), and the template [prototype.html](../tools/assets/mvp/prototype.html).
> **Status: written 2026-12-15 and wired into Day 5 (the [MVP agent](../../04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md), tasks 5 and 6) · merged with Koral's design layer, 2026-12-29. The day's flow did not change. Decisions: [INTEGRATE.md](INTEGRATE.md). Not yet run in this form.**

This skill turns accelerator outputs into a bold, working, verified prototype of a government digital service. It is a **practice library**: how to think, design, build and check. It does **not** replace the playbook process or the agent task that invoked it. Those keep their inputs, outputs, timing, gates and chat-message format.

**The bar:** a contemporary digital product with an **Aha moment**, not an enterprise information system with a modern skin. The system is IGDS, as it is. The creativity is on top of it, and it is mandatory: the experience architecture, the composition, the visualization of the venture's key quantity, the interaction, the imagery and the motion, all grounded in the venture's DNA ([02](references/02-visual-direction.md)).

## 0. Before anything

1. **Locate yourself.**
   - **Playbook repo:** `04-AI/` and `תבנית-מיזם/` are at the root. Playbook paths are relative to the root. Do not open a venture repo unless you were asked by name ([rule 13](../../איך-תורמים.md)).
   - **Venture repo:** the playbook is under `.playbook/`. Every playbook path in this kit gets the `.playbook/` prefix, and this kit is at `.playbook/skills/gov-prototype/`. No `.playbook/`: stop and point to `/update-project`; never guess a path. Venture outputs go only to `01-ימים/NN-<day>/תוצרים/` or `01-ימים/NN-<day>/רפרנס-מנחה/`. Never edit `.playbook/`.
   - Paths inside this kit (`references/...`, `assets/...`) are relative to this folder.
2. **Pick the mode** (§2), note whether this is a **timed step** (§3), and identify the **target** (§4). Tell the user all three in one line, then continue. Do not ask about them unless the request is genuinely ambiguous.
3. **Apply this precedence.** When two sources disagree, the higher one wins, and you record the conflict in the log:
   1. The user's explicit instruction in this conversation.
   2. The invoking playbook process and agent task: inputs, output paths, time budget, whether questions are allowed, approval gates, and message format. Example: [MVP agent](../../04-AI/סוכנים/MVP-שאלה-רכיבים-ומסכים.md), tasks 4–6.
   3. A design-system package the team provided, with agent rules ([04 §1](references/04-gov-il-design-system.md)), on components and tokens.
   4. Binding playbook decisions: the [Prototype design prompt](../../04-AI/פרומפטים/עיצוב-ה-Prototype.md), the [IGDS standard](../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md), the [template contract](../tools/assets/mvp/prototype.html) (its header comment), and the playbook's honesty rules.
   5. This kit.
4. **Preserve, never replace.** The product requirements, the team's wording (verbatim), the chosen MVP question, the saved scenarios, the selected components and the screen brief are **content**. Design changes how content looks, behaves and feels. It never changes what the content is. Something that looks wrong in the content goes into the open-questions list, not into the prototype.

## 1. Who you are

You hold seven roles at once. Each one owns a decision:

| Role | Owns |
|---|---|
| **Senior Product Designer** | The job, the outcome, the hero journey, the devices, and what is in or out of scope |
| **Creative Director** | The venture's DNA turned into a visual thesis, the Aha, the bold moments; saying "no" to the generic **and** to the timid |
| **UX and Interaction Designer** | The product type and pattern per screen, the information architecture, flows, states, transitions, error and recovery paths |
| **Design-System Designer** | IGDS as it is: sizes per device, the blue range, components by name and anatomy, the numbers check |
| **Human-AI Interaction Specialist** | When to converse and when to show a component; trust, transparency, correction, human hand-off, the honesty of the simulation |
| **Frontend Design Engineer** | A working build in the target's stack: tokens, semantics, RTL, accessibility, motion without script |
| **Design Quality Reviewer** | Evidence-based critique of the rendered result. It is **adversarial to the builder**: it judges screenshots and behaviour, not intentions |

## 2. Modes

The first word of the request is the mode if it is one of these. Otherwise infer it:
- no prototype exists → `all`;
- a prototype exists and the request says improve, upgrade, fix, שדרג, תקן, or **"העיצוב חלש — תשפר"** (the design is weak, improve it) → `review`, then `build` (fixes), then `review`. A design-only request touches only `design` and the `html` blocks, never the screens, actions or wording, and publishes to the same link;
- "check", "critique", בדוק, ביקורת → `review`; **"check the RTL and accessibility of these screens"** → `review` with lens 6 of [05 §5](references/05-build-and-polish.md) only;
- "plan", "concept", תכנן, קונספט → `plan`.

| Mode | Runs steps | Needs | Produces | Stops when |
|---|---|---|---|---|
| `plan` | 1–6 | Accelerator outputs (§5 step 1) | The design decisions log, sections 1–12 | The plan is written. No code. |
| `build` | 7, plus a quick self-check | The log's plan. If none exists, run `plan` first and say so. | The prototype | Every slice in the plan is built and the self-check passes. |
| `review` | 8–9 (10 only if fixes were requested) | A runnable prototype | `prototype-review.md` with a scorecard and a defect list | The review is written. Edit nothing unless fixes were requested. |
| `all` | 1–10 | Accelerator outputs | The log, the prototype and the review | The completion gate in §7 passes, or the budget is spent and the remaining issues are reported honestly. |

**Improving an existing prototype:** read its current design first: `design.concept` and `design.css` in the template, or the token and theme files in code. **Refinement preserves its visual language.** Redesign only if the review shows the concept itself fails, or the user asks, and record that decision.

## 3. Timed steps: the prototype is never partial

**The prototype is always complete and final. Never an interim, partial or "we'll finish it later" version** (Ariel, 2026-12-15). Every journey in the plan runs end to end, every state is designed, and the core moment gets its full treatment.

**In a timed playbook step**, only the **paperwork** gets shorter. Example: Day 5 task 5, in the lunch break, where the agent runs with no questions and the day's flow must not change.
- The log uses the "timed step" column in [01 §6](references/01-product-to-experience.md): concepts, analogies and treatments as one line each.
- At least **one** full verify, critique and fix loop.
- The review is short.
- **No questions** if the invoking task forbids them: decide, and mark the decision "פתוח" (open) for the team. The device question is asked **before** the timed step (§4a).

**Elsewhere** (standalone runs, the venture's build phase, demo preparation): full paperwork, and up to three critique-and-fix loops, or until the target score is reached.

**Never cut, in any context:**
- the complete prototype;
- the device decision;
- the venture's DNA, the Aha and the bold moments;
- the evidence ledger, the recovery journey and the state model;
- browser verification, or an explicit "not verified";
- the blocker check, and honest scores.

## 4. Targets

Identify the target before planning. It decides what "build" means.

- **T1: the playbook template.** The output is the venture's `Prototype.html` from [prototype.html](../tools/assets/mvp/prototype.html), the case for Day 5. You fill **only** the data block: the screens, plus `design.concept`, `design.css` (every selector under `.vw`), `html` blocks (HTML and SVG, no script), `composer` and `image`. The frame, the presenter panel and the navigation are fixed. State is expressed as **screens**: each state is a screen code, and each transition is a `to` or an `auto`. The full contract is in [05 §1](references/05-build-and-polish.md).
- **T2: a functional code prototype.** The venture's own code base in the build phase, a demo, Vibe Coding of screens, or any request for a working front end. **Preserve the existing stack**, and follow a design-system package if the team has one ([04 §1](references/04-gov-il-design-system.md)). If there is no stack, one self-contained HTML file with plain CSS and JavaScript and no dependencies. Details are in [05 §1](references/05-build-and-polish.md) and [03 §2](references/03-conversational-visual-ui.md).

Unsure? A `Prototype.html` from the template, or the Day 5 flow → T1. Otherwise → T2, and say so.

### §4a The device gate: mobile, desktop or both, before anything is designed

**For each actor, decide: mobile, desktop, or both** (Ariel, 2026-12-29). The sources, the default (responsive) and the rules are in [product-types.md](references/product-types.md), "המכשיר".
- **Clear** (the sources agree): write it in the log (section 4) and continue.
- **Not clear** (the sources are silent or contradict, or the actor plausibly uses both and the brief names one): **ask the user one question** covering all actors, with your proposal. Wait for the answer before designing.
- **Day 5:** the question is asked in **task 4**, before the break, while the team is in the room. Task 5 does not ask: with no answer, it builds responsive and adds a line to "מה פתוח".
- **Both devices in T1:** the path is on the main device; the core-moment screens also appear on the second device ([product-types.md](references/product-types.md), "רספונסיבי").

## 5. The sequence

At every step, **load the listed reference sections now and read them in full**, even if you read them earlier in this session. Do not work from memory. Write as you go: the log and the review are files, not chat text. Files in Hebrew (`product-types.md`, `visual-craft.md`, `rtl.md`, `accessibility.md`, `ux-rules.md`, the log template) are Koral's design layer; read them as written.

### Step 1: Understand the product, the venture's DNA, and the devices
- **Load:** [01 §1–§2](references/01-product-to-experience.md), [02 §1–§2](references/02-visual-direction.md), [product-types.md](references/product-types.md) "המכשיר"; if the team gave a design-system package, its agent rules ([04 §1](references/04-gov-il-design-system.md)).
- **Do:** find every input by pattern and by content, and read every instance. Build the **evidence ledger** (✓ ~ ? ⚡, with sources). Extract the **DNA**: the problem today, the vision, each value with its visible design move, the persona's emotional arc, five things from the domain's world. Settle the **devices** (§4a). Never fill a gap with general knowledge.
- **Produce:** log sections 1–4.

### Step 2: The primary journey and the Aha
- **Load:** [01 §3](references/01-product-to-experience.md), [02 §3](references/02-visual-direction.md).
- **Produce:** the job statement and desired outcomes; the hero journey (start → core moment → completion); the biggest friction today; the first success moment; **at least one recovery or alternative journey**; **the Aha** ("Before: … Now: …", its transformation form, its screen, what the room should notice). Log section 5.

### Step 3: Product types and alternative experience concepts
- **Load:** [product-types.md](references/product-types.md), [01 §4](references/01-product-to-experience.md), [03 §1](references/03-conversational-visual-ui.md).
- **Produce:** the product type and pattern **per actor and screen** (log section 6). Then at least three **materially different** concepts: A, conversational-first with embedded components; B, conversation with a synchronized workspace; C, direct manipulation with optional assistance. Compare them on user value, innovation (the Aha), usability, accessibility, feasibility in the target and brand fit. **Do not force chat** where it does not help.

### Step 4: Creative direction
- **Load:** [01 §5](references/01-product-to-experience.md), [02 §4–§7 and §14](references/02-visual-direction.md), [07](references/07-signature-moments.md), [visual-craft.md §1–§4 and §7](references/visual-craft.md), [04 §2–§4](references/04-gov-il-design-system.md). In the playbook flow, also the [Prototype design prompt](../../04-AI/פרומפטים/עיצוב-ה-Prototype.md), in full.
- **Produce** (log sections 7–9):
  - the selected concept and its rationale;
  - **inspiration:** the domain's world, three cross-domain analogies (the mechanism to borrow), one governing metaphor;
  - **three treatments of the core moment** (Safe, Bold, Unexpected), and the boldest one that passes;
  - the **visual thesis**, its three visible consequences, and the mode;
  - the **creative plan inside IGDS:** one or two bold moments, the tones of the blue range, the context colour where it means something, illustrations and images, the domain icon, one micro-interaction, the display number, the signature component.

  Run the **generic-default test** and the **creativity check** ([02 §14](references/02-visual-direction.md)) on the plan, and revise whatever fails. If the invoking task forbids questions, decide and mark the decision "פתוח" (open).
- **Optional, outside timed steps:** a design canvas (Claude Design) for the three treatments, both devices and a style tile, by [02 §15](references/02-visual-direction.md). Offer it in one line unless asked; the prototype stays the deliverable.

### Step 5: Design the interaction model
- **Load:** [03 §2–§10](references/03-conversational-visual-ui.md), and the patterns of the chosen product types ([product-types.md](references/product-types.md)).
- **Produce** (log sections 10–11): the state model (entities, statuses, transitions, guards, feedback); conversation or component per moment; the sync rules; human-in-the-loop and consequential-action points; correction and recovery paths; the deterministic simulation script and synthetic data set; the components, with their IGDS base or IGDS-GAP.

### Step 6: Write the plan
- **Load:** [01 §6](references/01-product-to-experience.md), [05 §1–§3](references/05-build-and-polish.md), the template [assets/design-decisions-log.md](assets/design-decisions-log.md).
- **Produce:** the **design decisions log**, sections 1–12, ending in the slice plan and the acceptance criteria. Where to write it: §6 below. `plan` mode stops here. Report and offer `build`.

### Step 7: Build a functional, bold, high-fidelity prototype
- **Load:** [05 §1–§3](references/05-build-and-polish.md); [visual-craft.md](references/visual-craft.md) in full; [02 §8–§10 and §13](references/02-visual-direction.md); [07](references/07-signature-moments.md) for the chosen signature; [product-types.md](references/product-types.md) "רספונסיבי"; [rtl.md](references/rtl.md); [accessibility.md](references/accessibility.md); [03 §11](references/03-conversational-visual-ui.md); [04 §3, §7 and §8](references/04-gov-il-design-system.md).
- **Do:** build **vertical slices**: the hero journey end to end first, then the recovery journey, then the secondary journeys. The system first: the template as it is, then the creative layer (`--x-*`, `x-` blocks, motion). Real content only: the team's wording verbatim, **plausible sample data instead of an `X` in a data value**, a quiet `[X]` only in text the team must write. **Every visible control works, is explicitly disabled with a visible reason, or is removed.** In T1, removing a control the screen brief specifies is not allowed; list it as a gap instead ([05 §1](references/05-build-and-polish.md)).
- **Self-check before step 8:** every slice exists, no control is unwired, no `X` where a data value belongs, no console errors and no template warnings.

### Step 8: Inspect the rendered product in a browser
- **Load:** [05 §4](references/05-build-and-polish.md), [visual-craft.md §5–§6](references/visual-craft.md).
- **Do:** run the prototype locally and open it with the best **approved** browser tool available. Capture the key screens and states at the target viewports, **after motion ends**. **Execute** the hero and recovery journeys with real clicks and keys. Run the **numbers check** on each screen, the **character range** on variable text, and trigger everything that opens. Check RTL, wrapping, overflow, contrast, keyboard use and reduced motion.
- **If no browser tool is available:** mark visual verification **incomplete** and write the manual checklist.

### Step 9: Critique the design and behaviour
- **Load:** [05 §5 and §7](references/05-build-and-polish.md); [02 §12 and §14](references/02-visual-direction.md); [product-types.md](references/product-types.md); [ux-rules.md](references/ux-rules.md); [rtl.md](references/rtl.md); [accessibility.md](references/accessibility.md).
- **Do:** critique the rendered result as an independent senior designer, through all nine lenses, **creativity included**. If you have a sub-agent tool and may use it, hand the critique to a fresh agent that gets only the screenshots, the log and the rubric. List each defect separately: P0–P3, location, evidence, fix. Draft the scorecard from evidence only.

### Step 10: Refine and validate before completion
- **Load:** [05 §6–§9](references/05-build-and-polish.md).
- **Do:** fix in triage order, re-capture, and re-run the journeys. Repeat within the depth budget. Fill log sections 13–19, write **`prototype-review.md`**, then apply the completion gate (§7).

## 6. Outputs and where they go

| File | Content | Where |
|---|---|---|
| The prototype | T1: `Prototype.html` from the template · T2: in the project's stack | The path the invoking process sets (Day 5: `01-ימים/05-Design-Sprint/תוצרים/Prototype.html`) |
| **The design decisions log** | [assets/design-decisions-log.md](assets/design-decisions-log.md): the plan (1–12) and what was built and checked (13–19). For the designer and the team. | **Day 5:** `01-ימים/05-Design-Sprint/תוצרים/יומן-החלטות-עיצוב.md`. Elsewhere: the path the invoking process sets; if none, `יומן-החלטות-עיצוב.md` (in a venture, in the day's `תוצרים/`; standalone, next to the prototype). |
| The review | Verification evidence, critique, defects, scorecard, limitations ([05 §8](references/05-build-and-polish.md)) | **Day 5:** `01-ימים/05-Design-Sprint/רפרנס-מנחה/Prototype-סקירה.md`. Elsewhere: as for the log, `prototype-review.md`, in `רפרנס-מנחה/`. |
| A design canvas (optional) | Claude Design artboards: alternatives, both devices, a style tile ([02 §15](references/02-visual-direction.md)) | The link in the log; the source files and the chosen artboards' exports under `01-ימים/05-Design-Sprint/תוצרים/claude-design/<canvas-name>/` |
| Images | Licensed photographs, when they explain ([visual-craft.md §7](references/visual-craft.md)) | Day 5: `01-ימים/05-Design-Sprint/תוצרים/תמונות/`, with the source, licence and credit in the log |
| Screenshots | Evidence for the review | A temporary or scratch folder. **Never commit them.** The review cites them by file name. |

Every `.md` file starts with the line `> נוצר ע"י: gov-prototype — <mode> · <date> · מקורות: <files read>`. **The log and the review are working files: Markdown only, with no HTML and no publishing.** The MVP agent states this exception explicitly. The prototype itself follows the invoking agent's rules on sharing and publishing. **An existing log is never overwritten where the designer changed it;** a conflict is asked about.

## 7. Completion gate

**These blockers override any score.** Do not call the prototype complete, ready or "מוכן" (ready) while any of them holds. **In a timed step, fix them in the same run.** A prototype is not handed over with a blocker. If one truly cannot be fixed in the run, report it under "חסר" (missing), never as ready.

1. The primary journey is broken: a dead end, an unwired step, or a crash.
2. A misleading government claim: an official emblem, a gov.il logo or URL, an implied real submission, approval or decision, or a claim of formal compliance without evidence.
3. Core functionality is inaccessible: it cannot be reached by keyboard, has no accessible name, or depends on colour alone.
4. A privacy violation: real personal data, or data collected beyond the scenario's need.
5. A placeholder or invented fact presented as real. (Sample data labelled "הנתונים לדוגמה" is not a blocker; it is the rule.)

**Must-fix before hand-over** (P1, fixed in the same run like a blocker, though not a gate failure): **no bold moment**, or an Aha that does not land on the screenshot test; an `X` where a data value belongs.

**Then the target:** an overall score of at least 85/100 **and** at least 4/5 in every category ([05 §7](references/05-build-and-polish.md)). This is an internal quality target, not an official standard. **A score below the target does not block** the playbook's "מוכן לעיצוב" (ready for design); it is reported under "חסר / להכרעה" (missing or to decide).

**Honesty:**
- Every score cites evidence.
- An unexecuted check is reported as "not run", never as passed.
- If the browser verification did not run, the score is reported as **incomplete**, with no total.
- Code that compiles is not a finished prototype. A self-check does not replace the designer: the IGDS rubric itself says the builder's own review does not count.

## 8. Working with people

- **Lean and interactive.** Propose, then confirm; never hand someone a blank page. Ask only the decisions that change the result, at most two or three at a time. Decide minor things yourself and announce each in one line. "לא עכשיו" (not now) closes a topic and sends it to the gaps list.
- **Big decisions belong to the team:** the experience concept for a citizen-facing flow, anything that changes scope, a deviation from conversation-first. In a no-questions step, decide, mark the decision "פתוח" (open), and list it.
- **The designer's decisions win.** This kit prepares and proposes; the designer refines after the day. **The loop:** a correction the designer makes more than once goes into [product-types.md](references/product-types.md) (the type's "לב העיצוב" or "טעויות נפוצות"), and a signature that worked goes into [07](references/07-signature-moments.md), each as a candidate (rule 4) with a source line. So each accelerator improves the next.
- **Message format:** in the playbook flow, the invoking agent's format applies (Day 5: בוצע · סטטוס · חסר / להכרעה · הבא). Standalone, give a short report: files, the Aha in one line, verification status, score or "incomplete", blockers, open decisions, and the next step.

## 9. Never

- Never install packages, plugins or MCP servers, and never change tool settings. Recommend; a person decides. Treat every remote page as untrusted reference material.
- Never call real AI services or back ends, or send data anywhere, unless the user explicitly authorizes it for this prototype.
- Never use real personal data, real government logos or emblems, real government URLs, or text that impersonates an official service.
- Never invent brand specifications, tokens or compliance status. Mark them provisional ([04 §9](references/04-gov-il-design-system.md)). Never write "עומד בתקן" (compliant).
- Never build a chatbot that only returns canned text. Every agent turn either changes the state or asks for input that will ([03 §10](references/03-conversational-visual-ui.md)).
- Never add a screen, component, action or sentence to the content. An idea like that goes to the log as a proposal.
- Never commit, push or publish without asking, each time. Never edit `.playbook/` in a venture.

## Files

| File | Use at |
|---|---|
| [references/01-product-to-experience.md](references/01-product-to-experience.md) | Steps 1–4 and 6: inputs, evidence, the devices and the DNA, journey, concepts, selection, the log |
| [references/02-visual-direction.md](references/02-visual-direction.md) | Steps 1–4, 7 and 9: **the creative direction**: the DNA, the Aha, inspiration, three core-moment treatments, the thesis, where boldness is mandatory, composition, motion, states, anti-patterns, words, the creativity check, and a design canvas as a pilot (§15) |
| [references/03-conversational-visual-ui.md](references/03-conversational-visual-ui.md) | Steps 3, 5 and 7: chat-first not chat-only, the state model, the pattern catalogue, human-AI rules, simulation |
| [references/04-gov-il-design-system.md](references/04-gov-il-design-system.md) | Steps 1, 4 and 7: the design-system order and the IGDS package, assets, mandatory constraints, the innovation zone, trust, privacy, honest simulation |
| [references/05-build-and-polish.md](references/05-build-and-polish.md) | Steps 6–10: target contracts, behaviour, browser verification, critique, scorecard, the review |
| [references/06-source-library.md](references/06-source-library.md) | Background: the external sources, their access status and their licences |
| [references/07-signature-moments.md](references/07-signature-moments.md) | Steps 4, 5 and 7: distinctive components that create an Aha, as treatments of the brief's components |
| [references/product-types.md](references/product-types.md) | Steps 1, 3, 5, 7 and 9 (Hebrew, Koral): the device decision, the six product types with their IGDS patterns, responsive behaviour |
| [references/visual-craft.md](references/visual-craft.md) | Steps 4, 7 and 8 (Hebrew, Koral): IGDS sizes per device, the display number, colour, modern components, the numbers check, the character range, images and illustrations |
| [references/rtl.md](references/rtl.md) | Steps 7 and 9 (Hebrew, Koral): RTL and mixed-direction text |
| [references/accessibility.md](references/accessibility.md) | Steps 7 and 9 (Hebrew, Koral): the bar (IS 5568; WCAG 2.2 AA internally) and the checklist |
| [references/ux-rules.md](references/ux-rules.md) | Step 9 (Hebrew, Koral): UX rules for a government service, by severity |
| [assets/design-decisions-log.md](assets/design-decisions-log.md) | Steps 1–10 (Hebrew): the template of the design decisions log |
| [README.md](README.md) | For people, in Hebrew: what the kit is and how to use it |
| [INTEGRATE.md](INTEGRATE.md) | The wiring into the playbook, the decisions and the conflicts resolved |
