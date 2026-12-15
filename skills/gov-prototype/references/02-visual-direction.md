# 02: Visual direction and craft

> Source: Ariel's directive, 2026-12-15, not in the repo (the list of what to encourage and what to discourage). Adapted, paraphrased, from: the Anthropic Frontend Design skill (ground the design in the subject's world; a compact token plan reviewed against the generic-default test before coding; spend boldness in one place; the calibration list of generated-design tells; copy as design material); Impeccable (the craft floor, the "refuse" list, the visitor modes, "refinement preserves"). Playbook: [עיצוב ה-Prototype](../../../04-AI/פרומפטים/עיצוב-ה-Prototype.md) (Ariel, 2026-12-02): one concept, one system, be bold in one or two places, studio critique. **In the Day 5 flow that prompt is binding, and its examples and studio questions apply alongside this file.** Details are in [06](06-source-library.md).

Used at steps 4, 7 and 9 of [SKILL.md](../SKILL.md).

## §1 A visual thesis before any code

1. **Ground the thesis in the subject's world.** The service's domain gives you the vocabulary that makes it unmistakable. Water, agriculture, permits, benefits, courts, health: each has its own materials, documents, rhythms and language. Before choosing anything, list **five concrete things from this service's world**: objects, documents, places, moments or phrases from the research.
2. **Write the thesis in one sentence.** Say how this service feels and why, derived from the persona, the values and the core moment. "Clean and modern" is not a thesis; every good service is clean. It must be **visible**: someone reading it should be able to predict the screens.
3. **Add three visible consequences.** Each states what the thesis forces in colour, type, layout or motion. Example: "a quiet file, not a form" means one big status number per screen, a single column with generous margins, and motion only when a document changes state.
4. **Name the mode** (adapted from Impeccable). A government prototype is usually **Operate**: the visitor completes a task, so ambition shows as precision, clarity and calm. The core moment and the first-run can be **Experience**: bolder, more expressive. Scale boldness by mode, not by habit.
5. **T1:** the thesis goes into `design.concept`. **T2:** put it at the top of the token or theme file, as a comment.

## §2 The token plan, and the generic-default test

Plan the system **once**, before styling screens. Keep it compact:

| Axis | Plan |
|---|---|
| **Colour** | Four to six named roles. The government base stays: IGDS primary blue, ink, backgrounds, and the semantic colours for success, warning, error and info ([04 §3](04-gov-il-design-system.md)). Add **one service accent**, with surfaces derived from it as tints, not new hues. Use 60-30-10: most of the screen quiet, secondary colour in fixed places, the accent only where it decides something (the primary action, the core moment). |
| **Type** | The template's font family ([04 §2](04-gov-il-design-system.md)). Four or five sizes, at a ratio of about 1.2–1.333. Two main weights. One bold heading per screen. **Numbers and statuses are heroes** ("3 מתוך 4", 3 of 4; "עד 15.12", by 15.12): large, with tabular numerals. |
| **Space** | A 4-pixel base and one scale: 4, 8, 12, 16, 24, 32, 48, 64. Tight inside a group, generous between groups, and more space above a heading than below it. |
| **Shape and depth** | One radius family: for example 12 for cards, 999 for pills, and less for inputs. Elevation **either** a border **or** a shadow, at most two levels. Nested cards: never. |
| **Motion** | 150–300 ms, ease-out, and every movement explains a change. One orchestrated moment at most, at the core moment. `prefers-reduced-motion` is always honoured. |
| **Illustration and imagery** | One style for the whole product: line or flat, two or three colours from the palette, simple shapes, SVG you draw. At most one illustration per screen, and only where it explains or warms: the opening, a success, an empty state, a hand-off, the core moment. |

**Then run the generic-default test** (adapted from the Anthropic skill). For each axis ask: *if I received a similar brief for a different service, would I land on the same choice?* If yes, it is a default, not a decision. Revise it toward the service's world, and record in the brief what changed and why. **The brief wins:** a pinned playbook decision, such as the IGDS base, the template font or the semantic colours, is a decision, not a default. Keep it.

## §3 Composition

- **One thing per screen.** For each screen, name the single thing the person must understand or do. It is the biggest, highest and highest-contrast element; everything else recedes. If two things compete, one moves to the next screen or into progressive disclosure.
- **Strong hierarchy:** one primary element, two or three secondary, the rest muted. One primary action per screen, always in the same place (on mobile, at the bottom, within thumb reach). Secondary actions look secondary.
- **Whitespace is structure.** Group by proximity before adding lines or boxes. Align text edges, cards and buttons to the same grid lines.
- **Structure is information.** Borders, numbering, labels and dividers must encode something real. Numbered markers only for real sequences. No label above a heading unless it carries information.
- **Progressive disclosure.** Show what this step needs. "למה צריך את זה?" (why is this needed?) and the details sit behind a disclosure. Advanced options sit behind a clear entry point.
- **Contextual interactions.** Controls appear where and when they are relevant (an edit next to the value, a retry next to the failure), not in a global toolbar.
- **Line length:** under about 70 characters of Hebrew body text. Hebrew line height around 1.5–1.6.
- **Composition is allowed to surprise** when it serves the message. Examples: asymmetry, a full-colour surface on one screen, a giant number, a timeline that is the whole screen. Surprise **once** per journey, at the core moment.

## §4 The signature element

**Spend your boldness in one place.** Every product gets **one** signature: a visual or interaction element people will remember, tied to the core moment and derived from the thesis. Examples (ideas, not a menu):
- a status that physically transforms ("בבדיקה" → "התקבל", in review → received);
- a checklist that fills itself as documents arrive;
- one timeline showing the whole process at a glance;
- a summary the person can edit in place;
- a comparison that rearranges as the person states a preference.

Everything around the signature stays quiet and disciplined. Before keeping any other decoration, apply Chanel's rule: remove one accessory.

## §5 Transitions and micro-interactions

- **Motion answers an action:** opening, expanding, confirming, a state change. It shows **what changed and where it went**. A document flies into the checklist; a counter ticks; a row highlights for a moment after an edit.
- Non-triggered motion is rare and deliberate: one page-load or reveal sequence at most, never fade-and-slide on every section.
- **Feedback within about 100 ms** for every press: a pressed state, then a loading state if the work takes longer. Simulated AI work shows **what** it is doing ("בודקת את המסמך…", checking the document…), not a bare spinner.
- **Reduced motion:** replace movement with an instant change, or a cross-fade under about 150 ms. Information conveyed by motion must also be conveyed by text or state.

## §6 States are designed, not defaulted

Each state answers the person's question in that moment.

| State | Must say | Must offer |
|---|---|---|
| **Empty** | What will be here, and why it matters | The first action: an invitation, not a void |
| **Loading or working** | What is happening, and roughly how long | A skeleton in the shape of the result; cancel where possible |
| **Needs review or partial** | What is done and what is missing, specifically | The single next step |
| **Error** | What happened and how to fix it, in plain language. Errors don't apologize and are never vague. | A recovery action next to the error; keep what the person already entered |
| **Success** | What was done, using the same verb as the action ("שליחה" → "נשלח", send → sent) | What happens next, and when; a receipt or reference; in a simulation, the simulation label |
| **Completion** | The journey's outcome, with a moment of warmth (an illustration is allowed here) | What the person can do now: download, track, or talk to a person |

## §7 Responsive: designed per size, not shrunk

- **Mobile (about 390 px):** one column, the primary action at the bottom, large targets, the conversation full-width, and the workspace as a pinned summary card or a sheet.
- **Tablet (about 768 px):** the workspace can sit beside the conversation in landscape, or as a sheet in portrait.
- **Desktop (about 1440 px):** the workspace and the conversation side by side, with more information, but still one hierarchy and fast scanning.
- **Reflow at 320 px** with no horizontal scrolling. Content survives 200% zoom.
- **T1:** each actor's device frame is the size class. Design the `.app` (mobile) and `.dapp` (desktop or tablet) blocks deliberately for their device. The page around the device is the template's and does not change.

## §8 Anti-patterns: refuse unless the brief earns them

Each of these is a default that shows up whatever the subject is. When you see one, rewrite the element.

| Anti-pattern | Instead |
|---|---|
| Generic admin dashboard: four charts and a KPI row when the person needs one answer | Answer the question. One status, one next step. |
| A navigation sidebar by reflex | Navigation only if there are several destinations the person chooses between. Conversation and context replace most navigation. |
| Repetitive card grids (icon, heading, text, times six) as the page structure | Vary the form by content: a list, a timeline, a comparison, a single focus |
| A traditional enterprise form as the default experience | A conversation that asks, prefills and offers answers. A form only when there is no alternative, and then short, staged and prefilled ([03 §4](03-conversational-visual-ui.md)). |
| Generic chatbot layout: bubbles only, text only | Conversation that renders components and changes the state ([03](03-conversational-visual-ui.md)) |
| Generic AI-generated look: purple-to-blue gradients, glass and blur, a cream background with serif type and a terracotta accent, a near-black background with an acid accent | The government base plus the service's own accent and world |
| Template chrome: a small label above every heading, meta strings joined with dots everywhere, "→" appended to every button, monospace as costume, the hero-metric block | Delete it. Structure only where it carries information. |
| Arbitrary gradients, coloured glow halos, decorative blur | Flat surfaces and tints. Depth only from one shadow scale. |
| Excessive rounded containers; cards nested in cards; a side-stripe border on rounded boxes | One radius family, a flat hierarchy, a full border or a tint |
| Badges and icons beside every word; emoji as icons | One icon set with one stroke. An icon supports a word; it never replaces one. |
| Default component-library theme (out-of-the-box look) | The token plan (§2) applied to every component |
| Fake metrics ("94% satisfaction"), invented statistics | Real or synthetic data **labelled** "לדוגמה" (for example); undefined values `[X]` |
| Placeholder content ("Lorem", "טקסט כאן", text here) | The team's microcopy, verbatim, and realistic synthetic data |
| Decorative visualizations with no user value | A visualization only if it answers a question faster than text |
| Light grey text on white; everything centred, the same size, the same weight | Contrast at or above AA ([04 §6](04-gov-il-design-system.md)); start-aligned; a deliberate scale |
| An illustration of smiling people, stock photography, clip art, mixed illustration styles | One drawn style, or none (§2) |

## §9 Words are design material

- **Plain, professional Hebrew**, written the way an Israeli professional would write it: short sentences, the service's words, not translated English ("מאפשר למשתמש לבצע", enables the user to perform; "חוויית משתמש משופרת", improved user experience).
- **Name things by what people understand**, not by how the system is built.
- **Actions say exactly what happens** ("שליחת הבקשה", send the request; not "אישור", OK). The same verb follows through: button → toast → receipt.
- **Address people inclusively.** Use the plural or a neutral form ("שאלו", ask; "ספרו", tell), as the playbook does.
- **Errors** name the problem and the fix. **Empty states** invite action. **No filler, no hype, no exclamation marks.**
- **The team's wording is verbatim.** Where you need copy the team didn't write, write it in the same voice, and only where the screen cannot function without it.

## §10 Before you call the design done

A short self-critique. The full critique is in [05 §5](05-build-and-polish.md).
1. Does every element have a purpose you can state in one line? Remove the ones that don't.
2. Is the most prominent thing on each screen the most important one?
3. Could you swap in another service's name and still have the design fit? If yes, it is not this service's design yet. Return to §1.
4. Is the signature element at the core moment, and is everything else quiet?
5. Remove one accessory.
