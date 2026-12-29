# 07: Signature moments, distinctive components that create an Aha

> Source: Ariel's directive, 2026-12-29, not in the repo: special, more distinctive components that fit the product and the venture's goal; Aha moments and WOW. Built from the transformation forms in [02 §3](02-visual-direction.md), the pattern catalogue in [03 §4](03-conversational-visual-ui.md), the product types in [product-types.md](product-types.md) (the "למה זה מתאים" treatment of type ה is Koral's, from round 4), the prompt's boldness ideas in [עיצוב ה-Prototype](../../../04-AI/פרומפטים/עיצוב-ה-Prototype.md), and the "עידן ה-AI" (AI era) patterns in [תרגום ערכים לפיצ'רים](../../../03-ידע/מתודות/תרגום-ערכים-לפיצרים.md).
> **Status: candidate (rule 4), written 2026-12-29. Not yet run.** Every signature that works in a cycle, after the designer refines it, is added here with its source line. So each accelerator raises the next one's bar.

Used at steps 4, 5 and 7 of [SKILL.md](../SKILL.md).

## How to use this catalogue

- **A signature is a treatment, not new content.** Each entry is a bold way to render a component **the brief already has**: a checklist, an upload, a summary, a stepper, a card. The design never adds a screen, a component, an action or a sentence ([05 §1](05-build-and-polish.md)). If a signature would need new content, it goes to the log as a proposal.
- **One or two per journey**, chosen by the Aha ([02 §3](02-visual-direction.md)) and traced to a DNA line ([02 §2](02-visual-direction.md)). Never one per screen.
- **Not a menu.** Start from the venture's metaphor and its key quantity. Adapt the entry to the domain's world, or invent a new one in the same spirit. An entry copied as-is, with no domain vocabulary, fails the swap test.
- **Built inside the system.** IGDS components keep their names, anatomy and states. The signature lives in composition, a drawn SVG, tones of the blue range, the context colour, and CSS motion.
- **T1:** an `html` block with `x-` classes, styled in `design.css`; navigation with `data-to` and `data-back`; no script. **T2:** a component in the project's stack.
- **Accessible by construction:** a text equivalent for every drawn quantity (`role="img"` and `aria-label`, or visible text beside it); every clickable part is a real link or button; reduced motion shows the final state.

## The catalogue

| # | Signature | The Aha it creates | Treatment of | Fits |
|---|---|---|---|---|
| 1 | **The living checklist** | "It is filling itself." Items turn from "חסר" (missing) to "התקבל" (received) as documents arrive, and the counter ticks. | `checklist` + `progress` | Service flow (ב), conversation (א) |
| 2 | **The journey rail** | "I see the whole process, and where I am." One line from start to finish: what is behind, the current step, what is ahead, with dates. | `stepper` | Every type with a multi-stage process |
| 3 | **The match lens** | "I understand why this fits me." Each deciding parameter on a scale, with the person's own threshold marked ("הגדרת לפחות 50%"), composing the overall match. | `progress` (`ring`) + `summary` | Decision proposal (ה) |
| 4 | **The document x-ray** | "It read my document, and I can see what it took." The uploaded document beside the extracted values, each linked to its place. | `upload` + `confirm` | Service flow (ב), conversation (א) |
| 5 | **The assembling object** | "As I talk, my request builds itself." The conversation on one side, the object assembling on the other, the latest change highlighted. | `split` + `confirm` or `summary` | Conversation (א) on desktop or tablet |
| 6 | **The deadline dial** | "I know exactly how long I have." Time as a shape: the remaining days as an arc, with the date and the next step. | `status` + `progress` | Service flow (ב), staff system (ג) |
| 7 | **The impact translator** | "My action means something." The result in the domain's own unit: tons diverted, litres saved, days shortened. | `kpis` or the result `card` | Dashboard (ד), decision proposal (ה) |
| 8 | **The calm queue** | "I know what to do next." The staff worklist sorted by urgency, with **one** item in focus and the reason it is first. | `table` or `list` + `split` | Staff system (ג) |
| 9 | **The decision card** | "The AI did the work; I decide." The agent's proposal, its source, and approve, edit or return, each with its consequence. | `card` (`badge`: "הצעת הסוכן") + `button`s | Staff system (ג), conversation (א) |
| 10 | **The proactive moment** | "It reached out before I had to ask." A message on the lock screen, opening straight into the right step. | `lock` + `push` | Every type with a proactive notice |
| 11 | **The receipt of rights** | "This is what I am entitled to, in my words." A receipt or certificate metaphor: what, how much, from when, and why. | `summary` or `confirm` | Information (ו), service flow (ב) |
| 12 | **The count-up reveal** | "That is the number that matters." The key number counts to its value while the explanation builds beside it. | `kpis`, `hero` or `progress` | The core moment of any type |
| 13 | **The warm hand-off** | "A person takes over, and already knows my case." The person who continues, their role, and what they already see. | `people` or `card` + `notice` | Conversation (א), every type with a `handoff` |
| 14 | **The map as a list** | "The nearest option, at a glance." A drawn SVG map beside the list that is its accessible equal. | `list` + `html` (SVG) | Only where location decides |

## Notes per signature

1. **The living checklist.** The transformation spans two or three screens in T1: the waiting state, the `auto` "בבדיקה" (in review) state, and the result. Status in text and an icon, never colour alone. The counter is the display number when this is the core moment.
2. **The journey rail.** Mobile: a compact horizontal rail at the top, the current step named. Desktop: a vertical rail in the side column, or the whole screen when the process **is** the core moment. Progress fills from the start side, the right in RTL ([rtl.md](rtl.md)).
3. **The match lens.** The scales are read-only: a marker or a fill, never a round handle that looks like a slider (Koral, round 5). The overall number is joined to the parameters, as their summary, near the top. Each parameter has a word of conclusion ("עומד", meets).
4. **The document x-ray.** The document is a drawn SVG in T1 (no real document, no external image). Each extracted value carries a source label ("מהמסמך שהעלית", from the document you uploaded). A value the agent is unsure of says so, with an action.
5. **The assembling object.** Both surfaces show the same values. The changed value is highlighted for one beat, and the agent's message states the change in one line ([03 §5](03-conversational-visual-ui.md)). On mobile, the object becomes a pinned summary card above the conversation.
6. **The deadline dial.** The date is written in full beside the arc (DD.MM.YYYY). Never alarming red unless it is a real error state; urgency is the semantic warning colour, with a word.
7. **The impact translator.** The unit comes from the domain's world ([02 §2](02-visual-direction.md)). The value is sample data, labelled once per screen ([visual-craft.md §1](visual-craft.md)), and listed in the log for the team to replace.
8. **The calm queue.** One focus item, not a highlighted row among many. The reason is a sentence ("הכי קרוב למועד", closest to its deadline), not a score. The decision sits next to the item, not at the end of the page.
9. **The decision card.** The proposal is labelled as the agent's, with its source, never as a decision. Each action says what it will do. The decision is recorded, and the route to a person stays visible ([03 §6](03-conversational-visual-ui.md)).
10. **The proactive moment.** The message names the person's situation, not the service's feature. Opening it lands on the exact step, with the context already loaded.
11. **The receipt of rights.** Paper-like composition: a header, the rows, a total, a reference. The simulation label is on it ([04 §8](04-gov-il-design-system.md)). No real reference-number format.
12. **The count-up reveal.** In T1, CSS only: an `@property` integer animated with `@keyframes`, rendered through `counter()`, or a reveal of the final value. Reduced motion shows the final value at once. **The screenshot is taken after the count ends.**
13. **The warm hand-off.** An illustration of the hand-off, not a stock photograph of a smiling person. "הנציג יראה את מה שכבר מילאת" (the representative will see what you already filled in), and when they will answer.
14. **The map as a list.** No external tile servers. The list carries the same information and works alone.
