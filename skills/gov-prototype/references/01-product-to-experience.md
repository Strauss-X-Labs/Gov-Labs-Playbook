# 01: From accelerator outputs to a product experience

> Source: Ariel's directive, 2026-12-15, not in the repo. Adapted from: the Impeccable `shape` command (discovery, then the brief; reach a confirmed brief before code); the Anthropic Frontend Design skill (ground the design in the subject; plan, then review against the brief); GOV.UK "Using, adapting and creating patterns" (start from evidence-based patterns, adapt only on evidence). Playbook: [Evidence והנחות](../../../03-ידע/מתודות/Evidence-והנחות.md), [MVP](../../../03-ידע/מתודות/MVP.md), [תרגום ערכים לפיצ'רים](../../../03-ידע/מתודות/תרגום-ערכים-לפיצרים.md). Details are in [06](06-source-library.md). · Ariel's directive, 2026-12-29, not in the repo: the design is grounded in the venture's values, vision and the problem it solves; check the devices before creating, and ask if unclear; one design document (the design brief and Koral's design decisions log merged).

Used at steps 1–4 and 6 of [SKILL.md](../SKILL.md).

## §1 Gather the inputs

**Search by pattern and by content, not by exact file name.** Read every instance, for example one persona card per persona. In a venture, outputs live in `01-ימים/*/תוצרים/` under the template's name, sometimes with a suffix. If an output is not in the day you expected, search every day, and the root `תוצרים/` of ventures that use the old layout.

| Input | Template (what it looks like) | Extract |
|---|---|---|
| MVP spec | [מפרט MVP](../../../02-תוצרים-וטמפלטים/מפרט-MVP.md) | The chosen MVP question and its parts. The saved scenarios, including the core moment ("הרגע שבמרכז") and the hand-off sentence. The selected components, with their microcopy, scenario step and value. The backlog components, which stay out. |
| Screen brief | [Draft 0 Wireframes](../../../02-תוצרים-וטמפלטים/Draft-0-Wireframes.md) · [בריף מסכים](../../../02-תוצרים-וטמפלטים/בריף-מסכים.md) | Actors and devices, screens and codes, `path`, the actions and where each leads, "מה פתוח" (what is open), and the context for the designer |
| Persona cards | [כרטיס פרסונה דיגיטלית ומפת אמפתיה](../../../02-תוצרים-וטמפלטים/כרטיס-פרסונה-דיגיטלית-ומפת-אמפתיה.md) | Situation, device, digital literacy, goals, fears, verbatim quotes, accessibility needs |
| Product values | [דף ערכי מוצר](../../../02-תוצרים-וטמפלטים/דף-ערכי-מוצר.md) | Value names, verbatim. What each value means to the persona. |
| Current journey | [מפת המסע הקיים](../../../02-תוצרים-וטמפלטים/מפת-המסע-הקיים.md) | Pain points, the biggest friction, where people drop out or call for help |
| New journey | [מפת המסע החדש](../../../02-תוצרים-וטמפלטים/מפת-המסע-החדש.md) | Stations, who does what (AI or a person), the range the MVP touches |
| Problem and opportunities | [בעיה ששווה לפתור](../../../02-תוצרים-וטמפלטים/בעיה-ששווה-לפתור.md) · [מטריצת אזורי הזדמנות](../../../02-תוצרים-וטמפלטים/מטריצת-אזורי-הזדמנות.md) | The root problem, and the opportunity the venture chose |
| Value proposition | [מפרט הצעת ערך](../../../02-תוצרים-וטמפלטים/מפרט-הצעת-ערך.md) | The promise, and how it differs from today |
| Lean Canvas, Decision & PIN | [לוח Lean Canvas](../../../02-תוצרים-וטמפלטים/לוח-Lean-Canvas.md) · [Decision and PIN](../../../02-תוצרים-וטמפלטים/Decision-and-PIN.md) | Pinned decisions, critical assumptions, next tests |
| Concept-test findings | [שאלון בחינת קונספט](../../../02-תוצרים-וטמפלטים/שאלון-בחינת-קונספט.md) and the validation body's findings | What users actually reacted to |
| Field material | Interview notes and quotes in the days' raw folders. Read them only; never edit raw material. | Verbatim quotes, with who said them |
| Existing prototype | `.../תוצרים/Prototype.html` (T1), or the code base (T2) | Its `design.concept`, its tokens, and its current screens. **Refine, don't restart.** |
| Product requirements and architecture | PRD and architecture documents, if the venture has them | Constraints that limit what the prototype may promise |

**Two things to settle from the inputs, before step 3:**
- **The devices, per actor:** mobile, desktop or both. The rules, including when to ask, are in [product-types.md](product-types.md) ("המכשיר"). Record them in the log (section 4).
- **The venture's DNA:** the problem today, the vision, each value, the persona's emotional arc, and five things from the domain's world ([02 §2](02-visual-direction.md)). Record it in the log (section 2). It is what makes the design this venture's, and not a generic one.

**Outside the playbook**, ask once for the equivalents: research, personas, journeys, requirements, brand assets.
**Missing input:** "Missing: [input]. I looked in [where]. Without it: [what it affects]." In an interactive session, ask. In a no-questions step, continue, and list the gap.

## §2 The evidence ledger

**Never mix what is known with what is assumed.** Use the playbook's four statuses from [Evidence והנחות](../../../03-ידע/מתודות/Evidence-והנחות.md): **✓ grounded** (evidence with a source), **~ assumption**, **? gap**, **⚡ contradiction**. A team decision, such as a pinned canvas or saved scenarios, is binding **content**, but it is ✓ only when it also has a source. Without a source, it is `~`.

Record **only the claims the design leans on**, at item level, not every sentence:

| # | Claim the design relies on | Status | Source (file · section) | Design consequence |
|---|---|---|---|---|
| E1 | The persona fills this in on a phone, on the move | ✓ | Persona card · "מכשיר" | Mobile-first hero journey, with the primary action in the thumb zone |
| E2 | Users don't know which document is needed | ~ | Not in research | An explanation component ("למה צריך את זה?", why is this needed), marked as an assumption to test |

**Rules:**
- Design decisions that rest on `~` or `?` go to the log's section 19 (assumptions, limitations and open decisions; §6).
- A ⚡ contradiction is never resolved silently. It goes to the open decisions.
- In the ledger and in the screen brief, an undefined quantity or professional content stays `[X]`: it is the team's content. **In the prototype**, a data value gets a plausible sample value, labelled once per screen, and text the team must write stays a quiet `[X]` ([visual-craft.md §1](visual-craft.md)).

## §3 Jobs, outcomes and the journey

Design around **what the person is trying to get done**, not around a feature list. Features are the means; the outcome is the point.

1. **The job statement:** "When [situation], [persona] wants to [motivation], so that [outcome]." Use the persona's words where the research has them.
2. **Desired outcomes:** two to four, each measurable as **behaviour** ("completes the request in one session without calling"), not feeling ("feels confident"). The MVP question already names the behaviour that matters. Anchor on it.
3. **The hero journey:** from first contact, through the core moment, to completion. Five to nine steps. For each step: what the person does, what they see, what the system or AI does, and the state that changes.
4. **The biggest friction today:** one sentence, from the current journey and the pain points, with its evidence ID from the ledger. The new experience must visibly remove it.
5. **The first meaningful success moment:** the earliest point where the person gets real value, such as "the agent already knows my details and shows me exactly what's missing". Shorten the path to it: prefill, skip steps, act proactively.
6. **Opportunities for fundamentally better interactions.** Check each one against the job:
   - proactive notice before the problem;
   - free-language request instead of navigation;
   - prefill from what is known;
   - an AI drafts and a person approves;
   - a source label;
   - a human second opinion, with context;
   - photo or voice instead of typing;
   - instant validation instead of waiting;
   - a live plan or timeline.

   These follow the "עידן ה-AI" (AI era) patterns in [תרגום ערכים לפיצ'רים](../../../03-ידע/מתודות/תרגום-ערכים-לפיצרים.md). Pick the one or two that change the experience most.
7. **The demonstration moment:** the moment that makes a room lean forward. In the playbook it is the **core moment** ("הרגע שבמרכז"): the behaviour the MVP question tests. Write it as the **Aha** ([02 §3](02-visual-direction.md)): "Before: … Now: …", and the form of the transformation. It gets the strongest design treatment.
8. **At least one recovery or alternative journey**, chosen from the real risks in the ledger:
   - a wrong or unreadable document;
   - the agent is unsure, or misunderstands;
   - the person corrects an earlier answer;
   - a hand-off to a human (the scenario's `handoff`);
   - an ineligible or partial result;
   - an interruption followed by a return.

   It must end in a clear state, never a dead end.

## §4 Explore at least three concepts

**Materially different** means the concepts differ in at least two of these:

- the primary input mode (talk, pick, or manipulate);
- where the person's main object lives on screen (inside the conversation, in a workspace beside it, or as the canvas itself);
- the form of the core moment.

Three skins on one layout are not three concepts. **Each concept fits the product type** of each actor and screen ([product-types.md](product-types.md)): a staff work queue is not a citizen's chat, even inside one venture.

| Concept | The idea | Usually right when |
|---|---|---|
| **A: Conversational-first, with embedded components** | The conversation is the spine. Rich components appear inside it: cards, checklists, upload with instant check, editable summary, choice chips. A small persistent status shows where the person stands. | The intent is ambiguous, the person needs guidance or explanation, the steps are few, and the use is mobile |
| **B: Hybrid, conversation plus a synchronized workspace** | The conversation sits beside a live object, such as a document, plan, comparison or timeline. Both surfaces edit **one state**: asking changes the object, and editing the object is acknowledged in the conversation. | The person builds or reviews something structured, there are several values to compare or adjust, and on desktop or tablet |
| **C: Direct manipulation, with optional assistance** | The person works directly on a visual model: a map, a timeline, a board, a calculator or a document. An assistant is available on demand, to explain, fill or check. | The task is spatial, comparative or numeric, expert or repeated use, or a precise adjustment matters more than guidance |

**For each concept, write:**
- a short narrative of three to five sentences;
- an ASCII sketch of the core moment;
- what the person does at the core moment;
- two strengths and two risks;
- how the recovery journey works in it.

In a timed step ([SKILL.md §3](../SKILL.md)), write one row per concept: idea · core moment · strength · risk.

**Compare.** Score each criterion from 1 to 5, with one line of evidence or reasoning. Do not decide by sum alone; weigh the criteria the evidence says matter most.

| Criterion | The question |
|---|---|
| User value | Does it remove the biggest friction and reach the first success moment fastest, for **this** persona? |
| Innovation | Is the core moment an Aha: something the person couldn't do before, beyond a nicer screen ([02 §3](02-visual-direction.md))? |
| Usability | Is it learnable at first use? Does it ask at most four things at any decision point? Is it forgiving? |
| Accessibility | Is it fully operable by keyboard and screen reader? Does it hold at 320 px, at 200% zoom, and with reduced motion? |
| Feasibility | Can it be built well **in the target**? T1: template blocks plus `html` blocks, no script. T2: the project's stack. Can it be built in the time budget? |
| Brand fit | Does it express the service inside the government identity ([04](04-gov-il-design-system.md))? |

**Don't force chat.** Conversation earns its place where intent is unclear, input is unstructured, explanation or reassurance is needed, or the person doesn't know what to ask for. A component is better where the person compares, adjusts precise values, scans structured data, picks from a known set, or repeats an action. Most good concepts mix both. See [03 §1](03-conversational-visual-ui.md).

**The playbook's standing decision** (Ariel, 2026-12-02, in [עיצוב ה-Prototype](../../../04-AI/פרומפטים/עיצוב-ה-Prototype.md)) gives conversation decisive priority. So in the playbook flow, A and B are the default candidates. C must still be explored, and it may win for a specific surface, such as a staff work queue. **If C is chosen for a citizen-facing primary journey, that is a deviation:** record it with its rationale and mark it "פתוח" (open) for the team.

## §5 Select and record

- **Interactive session:** present the comparison compactly, recommend one concept with its rationale, and ask **one** question: "Go with [concept]?" Allow "mix" as an answer: a named hybrid, with what it takes from each concept.
- **No-questions step** (example: Day 5 task 5): select the concept yourself, write the rationale, and add a line to the open decisions: "Concept [X] chosen because [Y]. Alternatives: [A, B]. Team to confirm."
- **Record** in the log (section 7): the selected concept, why it beat the others, what you took from the runners-up, and what would make you switch.

## §6 The design decisions log: `יומן-החלטות-עיצוב.md`

**One design document** (Ariel, 2026-12-29). It merges the kit's design brief and Koral's design decisions log, which recorded the same decisions twice. The template is [assets/design-decisions-log.md](../assets/design-decisions-log.md).

- **Before the build** (step 6), sections 1–12 are written. They are the contract between planning and building, and the baseline the review checks against.
- **During and after the build** (steps 7–10), sections 13–19 are filled: the sample data, the character ranges, the system, the per-screen decisions, the proposals, the check summary, and what is open.
- **For whom:** the designer, who continues from it after the day without guessing (Koral), and the team. Tables and bullets, not essays.

| Steps | Log sections | Full | Timed step (shorter paperwork, same complete prototype) |
|---|---|---|---|
| 1 | 1 Context · 2 The venture's DNA · 3 Evidence · 4 Devices | All rows | Context in three lines; **DNA and devices in full**; only the evidence rows that drive the design |
| 2 | 5 The journey and the Aha | Job, outcomes, the hero journey, the recovery journey, the Aha | Job plus the Aha, **in full**; the journey as a line of screen codes |
| 3–4 | 6 Product type and pattern · 7 Concept and inspiration · 8 Visual direction · 9 Creativity | Three concepts with narratives; three analogies; three core-moment treatments; the thesis and its consequences | Three concept rows; one line per analogy and per treatment; **creativity in full** |
| 5 | 10 Interaction model · 11 Components and states | The state model, transitions, sync, human-in-the-loop, simulation script; components with base, states and roles | The transitions table; components by name, base and states |
| 6 | 12 Build plan and acceptance criteria | Slices, gaps against the screen brief, verification plan, criteria | Slices plus five to eight criteria |
| 7–10 | 13–19 | All | The same, in short |

**The log must not:** add screens, actions or components that the screen brief does not have. Where the experience needs them, for example recovery screens, list them under section 12 as **gaps for the team**, and design within what exists until the team decides ([05 §1](05-build-and-polish.md)). Nor may it change the team's wording.
