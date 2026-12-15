# 01: From accelerator outputs to a product experience

> Source: Ariel's directive, 2026-12-15, not in the repo. Adapted from: the Impeccable `shape` command (discovery, then the brief; reach a confirmed brief before code); the Anthropic Frontend Design skill (ground the design in the subject; plan, then review against the brief); GOV.UK "Using, adapting and creating patterns" (start from evidence-based patterns, adapt only on evidence). Playbook: [Evidence והנחות](../../../03-ידע/מתודות/Evidence-והנחות.md), [MVP](../../../03-ידע/מתודות/MVP.md), [תרגום ערכים לפיצ'רים](../../../03-ידע/מתודות/תרגום-ערכים-לפיצרים.md). Details are in [06](06-source-library.md).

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
- Design decisions that rest on `~` or `?` go to the brief's "Assumptions and limitations" (§6, section 14).
- A ⚡ contradiction is never resolved silently. It goes to the open decisions.
- Invented numbers, thresholds or professional content: `[X]`. Illustrative data: "לדוגמה" (for example).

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
7. **The demonstration moment:** the moment that makes a room lean forward. In the playbook it is the **core moment** ("הרגע שבמרכז"): the behaviour the MVP question tests. It gets the strongest design treatment.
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

Three skins on one layout are not three concepts.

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
| Innovation | Is the core moment something the person couldn't do before, beyond a nicer screen? |
| Usability | Is it learnable at first use? Does it ask at most four things at any decision point? Is it forgiving? |
| Accessibility | Is it fully operable by keyboard and screen reader? Does it hold at 320 px, at 200% zoom, and with reduced motion? |
| Feasibility | Can it be built well **in the target**? T1: template blocks plus `html` blocks, no script. T2: the project's stack. Can it be built in the time budget? |
| Brand fit | Does it express the service inside the government identity ([04](04-gov-il-design-system.md))? |

**Don't force chat.** Conversation earns its place where intent is unclear, input is unstructured, explanation or reassurance is needed, or the person doesn't know what to ask for. A component is better where the person compares, adjusts precise values, scans structured data, picks from a known set, or repeats an action. Most good concepts mix both. See [03 §1](03-conversational-visual-ui.md).

**The playbook's standing decision** (Ariel, 2026-12-02, in [עיצוב ה-Prototype](../../../04-AI/פרומפטים/עיצוב-ה-Prototype.md)) gives conversation decisive priority. So in the playbook flow, A and B are the default candidates. C must still be explored, and it may win for a specific surface, such as a staff work queue. **If C is chosen for a citizen-facing primary journey, that is a deviation:** record it with its rationale and mark it "פתוח" (open) for the team.

## §5 Select and record

- **Interactive session:** present the comparison compactly, recommend one concept with its rationale, and ask **one** question: "Go with [concept]?" Allow "mix" as an answer: a named hybrid, with what it takes from each concept.
- **No-questions step** (example: Day 5 task 5): select the concept yourself, write the rationale, and add a line to the open decisions: "Concept [X] chosen because [Y]. Alternatives: [A, B]. Team to confirm."
- **Record** in the brief: the selected concept, why it beat the others, what you took from the runners-up, and what would make you switch.

## §6 The design brief: `prototype-design-brief.md`

Write it **before** implementation. It is the contract between planning and building, and the baseline the review checks against. Keep it tight: tables and bullets, not essays.

| # | Section | Full | Timed step (shorter paperwork, same complete prototype) |
|---|---|---|---|
| 1 | **Product context** | The service and its owner (generic: "הגורם המזמין", the commissioning body), the MVP question and its parts, and what the prototype must prove | Three lines |
| 2 | **Audience and user needs** | The personas, with situation, device, literacy and accessibility needs; the job statement; the desired outcomes | Job statement plus outcomes |
| 3 | **Evidence references** | The ledger (§2) | Only the rows that drive the design |
| 4 | **Selected experience concept and rationale** | The three concepts, the comparison, the choice, and what was taken from the others (§4–§5) | The three-row table plus the choice |
| 5 | **Information architecture** | Objects (the request, documents, appointments and so on) and their attributes; surfaces and where each object lives; navigation model | Object list plus surfaces |
| 6 | **Hero user journey** | Steps, each with what the person does, what they see, what the system does, and the state change; the core moment marked; the recovery journey | Steps plus the recovery journey |
| 7 | **Interaction model** | The state model, transitions, conversation and component split, sync rules, human-in-the-loop points, consequential actions, correction ([03](03-conversational-visual-ui.md)) | The transitions table |
| 8 | **Visual direction** | The visual thesis and its three consequences, the token plan, the signature element, the illustration style, and the generic-default test result ([02 §1–§2](02-visual-direction.md)) | Thesis, tokens, signature |
| 9 | **Component requirements** | For each component: purpose, IGDS base or a new component (and why), anatomy, states, accessible name and role, where it is used ([04 §3](04-gov-il-design-system.md), [03 §4](03-conversational-visual-ui.md)) | Name, base, states |
| 10 | **Application states** | Per surface: empty, loading, partial or needs-review, error, success, completion; plus first-run, hand-off and reset | The list |
| 11 | **Demonstration scenario** | Script: the starting state, the clicks and phrases, what to point out, the core moment, the reset; and the synthetic data set | Script plus data |
| 12 | **Implementation plan** | Target (T1 or T2); vertical slices in order; for T1, the screen codes per state and any gaps against the screen brief; for T2, the files, the store, the scenario runner; the verification plan (viewports, journeys) | Slices plus the verification plan |
| 13 | **Acceptance criteria** | Testable statements per slice ("given…, when…, then…"), plus the completion gate in [SKILL.md §7](../SKILL.md) | Five to eight criteria |
| 14 | **Assumptions and limitations** | `~`, `?` and ⚡ items; provisional brand decisions ([04 §9](04-gov-il-design-system.md)); simulation boundaries (what is scripted, what is not real); open decisions for the team | The same, in short |

**The brief must not:** add screens, actions or components that the screen brief does not have. Where the experience needs them, for example recovery screens, list them under §12 as **gaps for the team**, and design within what exists until the team decides ([05 §1](05-build-and-polish.md)). Nor may it change the team's wording.
