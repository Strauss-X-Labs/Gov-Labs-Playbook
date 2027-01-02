# 03: Conversational and generative UI, chat-first and not chat-only

> Source: Ariel's directive, 2026-12-15, not in the repo (the pattern list, one authoritative state, the honesty of the simulation). Adapted, paraphrased:
> - Microsoft HAX, the 18 Guidelines for Human-AI Interaction;
> - the Google People + AI Guidebook, the chapters "Mental Models", "Explainability + Trust", "Feedback + Control" and "Errors + Graceful Failure";
> - the Vercel AI SDK (tool calls rendered as typed message parts with lifecycle states; tool approval);
> - assistant-ui (a fixed component vocabulary, components that lock once answered, an undo window, human tools);
> - Google A2UI (UI described as data from a catalogue, not as code; a strict schema as the trust boundary).
>
> Playbook: [עיצוב ה-Prototype](../../../04-AI/פרומפטים/עיצוב-ה-Prototype.md), conversation interface with decisive priority (Ariel, 2026-12-02). Details are in [06](06-source-library.md).

Used at steps 3, 5 and 7 of [SKILL.md](../SKILL.md).

## §1 The principle: chat-first, not chat-only

**Conversation** understands intent, resolves ambiguity, guides, reassures and explains. **Visual components** give precision, comparison, fast input, an overview and reviewable state. A great government service uses each where it is strongest, on the **same** underlying state.

| The person needs to… | Lead with | Because |
|---|---|---|
| Say what they want in their own words; doesn't know the terms | Conversation | Free language removes the navigation burden |
| Understand why something is needed, or what happens next | Conversation, plus a disclosure | Explanation in context, at the moment of doubt |
| Pick from a small known set (at most four options) | A component: choices or quick replies | One tap beats typing |
| Enter structured data that already exists somewhere | Prefill plus an editable summary | Don't make people retype what is known (WCAG 3.3.7) |
| Upload or photograph a document | A component: upload with an instant check | Immediate, specific feedback |
| Compare options, or adjust precise values | A component: comparison, slider or table | Seeing differences side by side beats a description |
| Track progress across a long process | A persistent component: timeline, checklist or status | Visible without scrolling back through the chat |
| Review and confirm before a consequential step | A component: summary plus confirm | Reviewable, editable, explicit |
| Recover from a misunderstanding | Conversation plus choices | "Did you mean…?" with tappable options |

**The test for every screen:** is the person typing where a tap would do? Reading a long agent message where a component would show it at a glance? Scrolling back to find where they stand? Fix whichever applies.

## §2 One authoritative state

The conversation and every component are **two views of one state**. Nothing lives only in the chat transcript.

- **State:** the domain objects (the request, documents, appointments, eligibility answers), their statuses, and the journey position. In T2, one store. In T1, a written state model in the brief: **every screen is a snapshot of it**.
- **Events:** everything that can change the state, whatever its source. The person types an intent, taps a component, edits a field, or uploads; the simulated agent completes a check; a timer fires. **A typed intent and a component action that mean the same thing dispatch the same event.**
- **Transitions:** explicit and named, with a guard and visible feedback. Write them as a table in the design decisions log (section 10):

| From | Event (and its source) | Guard | To | Feedback in the conversation | Feedback in the workspace |
|---|---|---|---|---|---|
| `docs: 2/4` | `UPLOAD(payslip)`, upload component or "צירפתי" (I attached it) | The file is readable | `docs: 3/4` | "קיבלתי. נשאר רק אישור תושבות." (Got it. Only the residence certificate is left.) | The checklist row becomes "התקבל" (received); the counter becomes 3/4 |
| `docs: 2/4` | `UPLOAD(payslip)` | Unreadable | `docs: 2/4` plus the error | "התמונה מטושטשת — אפשר לצלם שוב באור?" (The photo is blurry. Can you take it again in better light?) | The row becomes "צריך תיקון" (needs fixing), with a retry action |

- **Views are projections.** The conversation renders the event history as turns. The workspace renders the current state. After any event, **both** must agree. Agreement does not mean they are identical.
- **Correction is an event too.** Editing an earlier answer creates a new event. Dependent values recompute, and dependent steps that may be affected are flagged ("בדקו שוב", check again), never silently kept.

**The generative-UI lifecycle.** A component the agent places into the conversation behaves like a tool call with states. The names below follow the Vercel AI SDK model, adapted:

| State | What the person sees |
|---|---|
| `pending` | A skeleton or "מכינה…" (preparing…), and what is being prepared |
| `ready` | An interactive component, with its controls enabled |
| `submitted` | **The component locks and shows the values that were submitted**, so the transcript stays truthful (from assistant-ui). It can be edited later through an explicit "עריכה" (edit), which creates a correction event. |
| `failed` | What failed, in plain language, and a retry or an alternative path |
| `approval-requested` → `approved` / `denied` | For consequential actions: the reason, the consequence, and an explicit verb (§8) |

**A fixed vocabulary.** The agent composes from a **known catalogue** of components (from A2UI and assistant-ui), never from arbitrary markup. In T1 the catalogue is the template's building blocks plus your designed `html` blocks. In T2, a small component registry. This keeps the design consistent and the simulation honest.

## §3 The state model in the log

Put this in the design decisions log (section 10, from [01 §6](01-product-to-experience.md)):

1. **Entities and their attributes**, with the synthetic values for the demo.
2. **Status values** per entity, named in the person's language: "בבדיקה" (in review), "התקבל" (received), "צריך תיקון" (needs fixing), "חסר" (missing).
3. **The transition table** (§2), covering the hero journey, the recovery journey and the corrections.
4. **The derived values**, such as a counter, an eligibility result or a deadline, and what they depend on.
5. **Which surface shows what:** a conversation-only fact (rare: chit-chat), a workspace fact, or both.
6. **T1 mapping:** state snapshot → screen code. For example: `A3` = docs 2/4, waiting; `A4` = checking (with `auto`); `A5` = docs 3/4; `A5e` = the unreadable upload. **Every snapshot must already exist as a screen in the screen brief.** Missing ones are gaps ([05 §1](05-build-and-polish.md)).

## §4 The pattern catalogue

**The screen's skeleton comes first**, by product type: conversation, mobile service, staff system, dashboard, decision proposal or information, each with its IGDS guideline cards and common mistakes ([product-types.md](product-types.md), from Koral's skill, merged 2026-12-29). This catalogue covers the moments inside those skeletons. The distinctive treatments that create an Aha are in [07](07-signature-moments.md).

"T1" names the template building blocks in [prototype.html](../../tools/assets/mvp/prototype.html). "IGDS" names the base component from the [IGDS standard](../../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md). IGDS has **no** conversation components: bubbles, quick replies and the composer are built on IGDS foundations (tokens, type, focus, Button, Tag).

| Pattern | Use when | Must have | T1 | IGDS base |
|---|---|---|---|---|
| **Conversational task execution** | The agent performs a step on the person's behalf | Every turn changes the state or asks for input; a visible status of what it is doing; the result shown as a component, not as prose | `agent` + `status` + the result component; `auto` for the working state | none (built on the base) |
| **Context-aware suggested actions** | The likely next replies are known | At most four, from the **current** state; never the only path (free text stays open); disappear once used | `quick`; `composer` always present in conversation screens | Button (secondary, small) |
| **Interactive cards in the conversation** | One object needs one decision | A title, the key fact, one primary action, a status tag | `card` (`badge`, `to`) | Card, Tag |
| **Embedded forms** | Structured input with no other source | Short (at most four fields per step), staged, prefilled, labels above fields, inline validation, data kept on error | `field`, `choices`, `button` inside the conversation | Input, Dropdown, Date picker, Radio, Checkbox |
| **Choice controls** | Picking from a known set | Visible options with a sub-line where needed; single or multi stated; a selected state not shown by colour alone | `choices` (`multi`) | Radio, Checkbox, Segmented control, Toggle |
| **Editable summaries** | Showing what is known, before acting on it | One row per fact; edit per row; source per row ("מהמסמך שהעלית", from the document you uploaded); the edit returns to the same place | `confirm` (`editable`), `summary` (rows with `to`) | List, Table, Button (link) |
| **Document previews** | The person must recognize or verify a document | A thumbnail or rendering, the relevant part highlighted, what was extracted beside it | `html` (an SVG document) or `image` (an uploaded asset) | Card (media) |
| **Side-by-side comparison** | Two to four options with trade-offs | The same attributes per option, differences highlighted, a recommendation labelled as one, a choose action per option | `split`, `table`, or `html` | Table, Card |
| **Timelines** | A multi-stage process | Where am I, what is done, what is next, with dates; current step announced | `stepper`, or `html` (`x-timeline`) | Step indicator |
| **Contextual visualization** | A quantity answers the question faster than words | One question per visualization; a text equivalent; no decoration | `progress` (`ring`), `html` (SVG) | Progress bar |
| **Interactive checklists** | Several items with independent statuses | Per-item status in text plus an icon; an action per item; an overall count | `checklist` (`done`, `pending`, `review`, `fix`, `wrong`, `todo`) | Checkbox or List, plus Tag |
| **Maps** (only where location matters) | Choosing a branch, an area or a route | **Always a list alternative**; no external tile servers without authorization | `html` (a drawn SVG map) plus `list` | none |
| **Dynamic results** | An outcome depends on the inputs (eligibility, amount, date) | Shows what drives it ("כי ציינת…", because you said…); updates on correction; labelled as an estimate when it is one | `summary`, `kpis`, `card` | Card, Table |
| **Inline validation** | Any input that can be wrong | At the component, after the person leaves the field or submits (not on every keystroke); text plus an icon; how to fix it | `field` (`error`), `upload` (`fix` or `wrong`) | Error message |
| **Confirmations and approvals** | A consequential or irreversible action | What will happen and to whom, an explicit verb, cancel, the simulation label | `confirm` plus `button`; a modal only when interruption is warranted | Modal, Banner |
| **Contextual workspace** | A persistent object the person builds or reviews | Visible beside the conversation (desktop) or pinned above it (mobile); highlights what just changed | `split` (`main` / `side`) on desktop or tablet; a pinned `card` or `status` on mobile | Drawer, Card |
| **Human-in-the-loop decision point** | The AI proposes and a person decides (the citizen or a clerk) | The proposal labelled as the AI's, with its source; approve, edit or reject; the person's decision recorded; a route to a human | `card` (`badge`: "הצעת הסוכן", the agent's proposal) plus `button`s; `people` for staff | Card, Tag, Button |

## §5 Conversation and a synchronized workspace

- **Layout:** the surface that holds the person's **main object** gets the larger area. The conversation keeps a persistent column on desktop and becomes the main surface on mobile. RTL: the reading start is on the right. Place the primary surface where the eye lands first, and keep the composer anchored at the bottom of the conversation column.
- **Conversation to workspace:** when a request changes the object, the workspace updates **and marks the change**: a brief highlight, "עודכן עכשיו" (updated just now), or the changed value emphasized. The agent's message states the change in one line.
- **Workspace to conversation:** when the person edits the object directly, the conversation acknowledges it in one line, with any consequence ("עדכנת את תאריך הלידה — זה משנה את הזכאות ל־X", you updated the date of birth; this changes the eligibility for X). It never asks them to repeat the edit in words.
- **No double sources of truth.** A value shown in both places is always the same value.
- **T1:** depict the synchronization across consecutive screens, the same values on both sides, with the highlight on the changed one. Keep a continuity table in the log (section 10): value → the screens where it appears → the expected value.

## §6 Human-AI interaction rules the prototype must show

Condensed from HAX and PAIR. The review checks each one ([05 §5](05-build-and-polish.md)).

1. **At the start, show what the service can and can't do** (HAX 1–2). One opening line plus examples, not a wall of text. Explain the **benefit**, not the technology (PAIR).
2. **It is clearly an AI agent, not a person.** A consistent name and avatar, an "AI" label, and a visible route to a person at every moment (PAIR: don't imply human-level understanding).
3. **Time and context** (HAX 3–4): proactive messages only when relevant to the current task. Show only information relevant now.
4. **Efficient invocation, dismissal and correction** (HAX 7–9): suggestions are easy to ignore; every AI output is easy to edit or undo.
5. **Scope when in doubt** (HAX 10): when the intent is unclear, offer two to four interpretations as choices. Don't guess silently.
6. **Say why** (HAX 11; PAIR): a source label on AI-derived content ("לפי תלוש השכר שהעלית", based on the payslip you uploaded). The "why" is mandatory when the stakes are high.
7. **Remember recent interactions** (HAX 12): never ask again for what was already given (WCAG 3.3.7).
8. **Convey consequences** (HAX 16): before an action, say what it will change. After it, say what changed.
9. **Calibrate trust** (PAIR): show uncertainty honestly ("לא בטוחה שזה המסמך הנכון", not sure this is the right document) with a next step. Never fake certainty.
10. **Global control** (HAX 17): pause, start over, or talk to a person, always reachable.
11. **Errors** (PAIR): say what the AI needs or can't do, give a path forward, offer a manual or human alternative, and be human, not mechanical.

## §7 Correction and recovery: design them, don't hope

| Situation | Design |
|---|---|
| The person wants to change an earlier answer | An edit from the summary or the locked component → back to that point → state recomputed → affected steps flagged |
| The agent misunderstood | "לא לזה התכוונתי" (that's not what I meant) is always available as a quick reply → disambiguation choices → continue from the corrected intent |
| Low confidence | Say so, offer the likely options, and offer a person |
| Wrong document, or unreadable input | A specific reason ("זה אישור מ־2023; צריך מהשנה האחרונה", this is a 2023 certificate; we need one from the last year), keep the progress, one action to retry |
| A hard-to-reverse action | An undo window (a few seconds, with a visible countdown), or a confirmation first (§8) |
| A dead end or failure of the AI | A non-AI path: hand-off to a person, with the context carried over ("הנציג יראה את מה שכבר מילאת", the representative will see what you already filled in) |
| Interrupted and returning | "המשך מאיפה שעצרת" (continue where you stopped), with the state preserved and a one-line recap |

## §8 Consequential actions need explicit confirmation

- A submission, a payment, a consent, a deletion, sending data to a body, or booking: the **confirm** pattern with a summary of what will happen, who receives what, an explicit verb ("שליחת הבקשה", send the request), and "ביטול" (cancel).
- Irreversible actions say so. Consent is opt-in and specific, never pre-ticked.
- **The simulation label** sits on every consequential confirmation and success: "בסימולציה — לא נשלח לשום גוף" (simulated: nothing was sent to any body). See [04 §8](04-gov-il-design-system.md).

## §9 Transparency about AI content

- Label what the AI produced, suggested or extracted, versus what the person entered or a clerk decided. Use a source label, as in the playbook's "תווית מקור" pattern.
- Show what data the agent used, and only the data it needs (privacy, [04 §7](04-gov-il-design-system.md)).
- A recommendation is labelled as a recommendation, never presented as a decision.

## §10 The simulation: realistic, deterministic, honest

Unless real AI integrations are **explicitly required and authorized**, simulate the AI:

- **Deterministic scenarios.** A scripted demo path (the hero journey plus the recovery journey) driven by synthetic data. The same inputs always give the same result.
- **Meaningful behaviour, not canned text.** Every agent turn does at least one of three things: changes the state, renders a component, or asks for input that will change the state. **A turn that only talks is a defect**, unless it answers a question.
- **Free text in T2:** a small intent matcher over the scenario's known intents (keywords and synonyms in Hebrew) plus a fallback. The fallback says what the agent can do here and offers choices. It never pretends to understand.
- **Free text in T1:** the `composer` shows the open conversation. Its `to` leads to the screen where the scripted message was "sent". Say in the review that this is scripted.
- **Latency:** simulate believable work (roughly 0.6–2.5 seconds), with a status line that says what is happening. T1: a screen with `auto`.
- **Synthetic data only:** fictional names, IDs, addresses and amounts, plausible but clearly fictional. Never real personal data.
- **Demo controls (T2):** reset to the start; jump to the core moment; switch scenario (hero or recovery), for example through `?scenario=` and a reset control outside the product UI. T1 already has its presenter panel, so don't add these.

## §11 Accessibility of a conversational interface

- **The transcript** is a log region: `role="log"`, with polite announcements of new messages. Status lines ("בודקת…", checking…) are `role="status"` (WCAG 4.1.3: status messages without moving focus). **T1:** the template does both by itself, since 2026-12-15.
- **Focus:** after sending, focus stays in the composer. New components never steal focus. When a component needs the person's action, announce it, and make it the next element in the tab order.
- **Keyboard:** Enter sends and Shift+Enter makes a new line. Quick replies are buttons in a labelled group. Every component is fully operable with Tab, Enter, Space, the arrow keys and Esc. No keyboard traps (2.1.2).
- **Names and roles:** each component has an accessible name ("רשימת מסמכים, 3 מתוך 4 התקבלו", document list, 3 of 4 received). Locked components announce their submitted values.
- **No dragging-only interactions** (2.5.7). Targets are at least 44×44 px, the playbook's bar, which is stricter than the WCAG 2.2 AA minimum of 24×24.
- **No time limits** on reading or answering. The undo countdown is extendable or has a pause.
