# 02: Creative direction, from the venture's DNA to a bold, memorable prototype

> Source: Ariel's directive, 2026-12-29, not in the repo: more boldness; interfaces that create Aha moments and WOW; special, distinctive components that fit the product and the venture's goal; a design that is grounded in, and reflects, the venture's values, its vision and the problem it solves; stay with the government design system, vary it, and allow creativity. **Replaces** the "spend boldness in one place" ceiling of 2026-12-15 with "one or two bold moments, and they are mandatory". Ariel's directive, 2026-12-15, not in the repo (what to encourage and discourage). Koral's notes, not in the repo: after round 4, 2026-12-13, "אני לא רואה שמופעלת יצירתיות… ה-DS כחול, נכון, אבל יש גוונים שונים וגם איורים שאפשר להשתמש בהם" (I don't see creativity at work; the DS is blue, but it has different shades and illustrations you can use); after round 5, 2026-12-15, the bold moment goes at the top. Adapted, paraphrased, from: the Anthropic Frontend Design skill (ground the design in the subject's world; the generic-default test; copy as design material); Impeccable (the craft floor, the "refuse" list, visitor modes, "refinement preserves"). Playbook: [עיצוב ה-Prototype](../../../04-AI/פרומפטים/עיצוב-ה-Prototype.md) (Ariel, 2026-12-02): one concept, one system, be bold, studio critique. **In the Day 5 flow that prompt is binding**, and its examples and studio questions apply alongside this file. Details are in [06](06-source-library.md).
> **Status: rewritten 2026-12-29, when the kit absorbed Koral's design layer · §15 (a design canvas, a pilot) added the same day · Not yet run.**

Used at steps 1, 3, 4, 7 and 9 of [SKILL.md](../SKILL.md); §15 also after the day, with the designer. The system values (sizes, spacing, colour, components) are in [visual-craft.md](visual-craft.md). The signature components are in [07](07-signature-moments.md).

## §1 The bar: an Aha, and a WOW, inside IGDS

- **An Aha moment** is the instant the persona understands, at a glance, that the service now does something that used to be hard, slow or impossible. It is tied to the MVP question: it is the **core moment** ("הרגע שבמרכז"), seen from the persona's side.
- **A WOW** is craft plus surprise: something the room has not seen in a government service, executed so precisely that it looks inevitable.
- **Where boldness lives:** the experience architecture, the composition, the visualization of the venture's key quantity, the interaction, the imagery and the motion. **Where it does not live:** in recolouring the design system, in enlarging text, or in decoration. The system stays IGDS ([visual-craft.md](visual-craft.md)); the creativity is on top of it, and it is mandatory.
- **A prototype with no bold moment is not finished.** One or two bold moments per journey, the core moment first. A timid, correct prototype is a defect (P1), not a safe result.

## §2 The venture's DNA: read it before designing

A bold design that could belong to any service is decoration. Boldness earns its place by expressing **this** venture. Before step 3, extract the DNA from the inputs ([01 §1](01-product-to-experience.md)) and write it into the log (section 2 of the [design decisions log](../assets/design-decisions-log.md)):

| DNA line | Where it comes from | What it gives the design |
|---|---|---|
| **The problem, today** | The problem worth solving; the current journey: its biggest friction, where people drop out or call | The "before" picture that the Aha must visibly beat |
| **The vision and the promise** | The value proposition; the Lean Canvas; the new journey | The "after" that the core moment must make tangible |
| **Each product value, verbatim** | The product-values page; the components table ("התנהגות הממשק", the interface behaviour) | For each value, one **visible** design move: a component treatment, a composition, a motion, an image. A value with no visible expression is a gap. |
| **The persona's emotional arc** | Persona cards: fears, goals, verbatim quotes; the moment of contact | Where the journey starts emotionally (anxious, lost, rushed, suspicious) and where it must end (oriented, relieved, confident). The visual temperature follows the arc: calm and precise at the start, warm at success. |
| **The domain's material world** | The research, the field material, the venture's own words | **Five concrete things**: objects, documents, places, units, rhythms or phrases. They are the visual vocabulary: shapes, textures, units of measure, metaphors. |

**The trace rule:** every bold move must trace to a DNA line. In the log, each one names the line it expresses. A bold move with no line is removed.

## §3 The Aha moment, designed on purpose

1. **Write it in one line:** "Before: [what the persona goes through today, from the current journey]. Now: [what the persona sees or does at the core moment]."
2. **Make it a transformation the person witnesses**, not a sentence that announces it. The common forms:
   - **Collapse:** many becomes one (twelve documents become one green check; four offices become one conversation).
   - **Reveal:** the hidden becomes visible (why you are eligible; what the system already knows about you; where your request stands).
   - **Anticipation:** the service acts before being asked (the proactive message on the lock screen; the form already filled).
   - **Translation:** bureaucratic becomes personal ("זכאות לפי סעיף 4ב" becomes "תקבלו ₪3,200 ב־15.01").
   - **Assembly:** the conversation builds an object live, beside it (a plan, a request, a comparison).
   - **Re-ordering:** options rearrange by what the person said matters.
   - **Certainty:** a vague wait becomes a concrete, trackable state with a date.
3. **Place it in the first view of its screen**, never below the fold (Koral, round 5). Everything else on that screen is quiet.
4. **Choreograph it across the path:** the screen before sets up the tension (the question, the waiting, the "בבדיקה" state with `auto`); the Aha screen resolves it; the screen after confirms it (the receipt, the next step).
5. **Tell the presenter:** the `note` of the Aha screen says what the room should notice, and what it proves in the MVP question.

## §4 Inspiration: look outside before drawing

Write this quickly, in the log (section 7). It prevents the regression to the average screen.

1. **The domain's world.** From the five things (§2), pick the one or two that can carry a visual idea: a shape (a plot, a pipe, a ledger, a stamp), a unit (tons, litres, days, shekels), a rhythm (seasons, shifts, deadlines).
2. **Three cross-domain analogies.** Products people love that solved a similar **job**, outside government. For each, name the **mechanism** to borrow, never the look or the brand. Examples of mechanisms: live tracking that turns waiting into certainty; a boarding pass that shows exactly what is needed at this moment; a bank's insight that turns a number into meaning; a map's arrival time; a fitness ring that makes progress a shape; a receipt that is proof.
3. **One governing metaphor.** Choose one; it decides the layout, the signature component and the motion. The prompt's examples are the model: "לוח מחוונים של טייס" (a pilot's dashboard), "תחנת רכבת" (a train station), "מחברת אישית" (a personal notebook).
4. **Never copy** a brand, a product's visual identity, or a real government service's look.

## §5 Diverge on the core moment, then converge

Most designs fail by settling on the first idea. **For the core moment only**, sketch three treatments, as an ASCII sketch or one paragraph each:

| Treatment | What it is |
|---|---|
| **Safe** | The standard IGDS way: the right components, well composed |
| **Bold** | A new interaction or visualization: the venture's key quantity drawn; the object assembling beside the conversation; a state that physically transforms |
| **Unexpected** | Breaks one convention on purpose: the whole screen is the timeline; the answer comes before the question; the metaphor becomes the layout |

**Select the boldest treatment that passes four checks:** the three-second test; IGDS fidelity (the components keep their names, anatomy and states); buildability in the target (T1: template blocks, `html` blocks and `design.css`, no script); accessibility. Often the answer is the Bold structure with Safe controls. Record the rejected treatments in the log: the designer may revive them.

**Timed step:** three lines, one per treatment, and the choice.

**Untimed, with a design canvas available:** sketch the three treatments as three artboards side by side, with the same content, so the team and the designer compare them by eye (§15).

## §6 The visual thesis

1. **Write the thesis in one sentence**, from the DNA and the metaphor. It says how this service feels and why. "Clean and modern" is not a thesis; every good service is clean. It must be **visible**: someone reading it should be able to predict the screens.
2. **Add three visible consequences.** Each states what the thesis forces in colour, type, layout or motion. Example: "a quiet file, not a form" means one big status number per screen, a single column with generous margins, and motion only when a document changes state.
3. **Name the mode** (adapted from Impeccable). Most screens are **Operate**: the visitor completes a task, so ambition shows as precision, clarity and calm. The core moment and the first run are **Experience**: bolder and more expressive.
4. **T1:** the thesis goes into `design.concept`. **T2:** at the top of the token or theme file, as a comment.
5. **The generic-default test** (adapted from the Anthropic skill): for each choice ask, *if I received a similar brief for a different service, would I land on the same choice?* If yes, it is a default, not a decision. Revise it toward the venture's world, and record what changed. **A pinned playbook decision is a decision, not a default:** the IGDS base, the template font, the semantic colours, the primary blue. Keep them.

## §7 What stays fixed, and where boldness is mandatory

**Fixed, always** ([visual-craft.md §1–§3](visual-craft.md)):
- the primary action, links, selection, focus and progress, in IGDS blue;
- the IGDS components, by name, anatomy and states;
- the type scale and sizes per device, except one display number ([visual-craft.md §1](visual-craft.md));
- the semantic colours, in their meaning only;
- the template's tokens (`--brand`, `--soft`, `--tint`, `--nh`, `--ink` and the others) and the device frame.

**Mandatory creativity** (Koral, 2026-12-13: the limit is **what** changes, not **how much** is created):
- **One or two bold moments per journey**, the core moment first, in the first view. The toolbox (ideas, not a menu):
  - a full-bleed surface in a deep tone of the blue range, with white text, for the core moment;
  - one display number ([visual-craft.md §1](visual-craft.md)) joined to its explanation;
  - a drawn SVG visualization of the venture's key quantity (tons recycled, days saved, match to requirements);
  - composition that breaks the card: an element overflowing its card, an asymmetric split, a timeline that is the whole screen;
  - a state transformation the person watches, in CSS (§9);
  - a realistic photograph of the thing itself: the material, the product, the place ([visual-craft.md §7](visual-craft.md));
  - a drawn illustration that carries the metaphor;
  - a signature component ([07](07-signature-moments.md)).
- **Tones and depth** from the blue range, so not every card is white and equal: a surface behind a zone, a highlighted card, a band.
- **Context colour where it means something**: in illustrations, icons, data visualization, the bold moment's zone, category markers. Never as the product's colour ([visual-craft.md §2](visual-craft.md)).
- **Illustrations** in the IGDS illustration palette, plus the context colour; **one icon or symbol from the domain**, repeated consistently; **one explaining micro-interaction**.

**The limits:**
- Understanding comes first. If the decoration needs explaining, it goes.
- Someone who knows IGDS recognizes it immediately.
- **Remove the bold moments, and a clean IGDS screen remains.** If a bold move changed the buttons, the sizes or the components, it went too far.

## §8 Composition

- **One thing per screen.** Name the single thing the person must understand or do. It is the biggest, highest and highest-contrast element; everything else recedes. If two things compete, one moves to the next screen or into progressive disclosure.
- **Strong hierarchy:** one primary element, two or three secondary, the rest muted. **One primary action per screen: the task of this screen**, not the product's most important action, always in the same place (on mobile, at the bottom, within thumb reach).
- **Whitespace is structure.** Group by proximity before adding lines or boxes. Align text edges, cards and buttons to the same grid lines.
- **Structure is information.** Borders, numbering, labels and dividers must encode something real. No label above a heading unless it carries information.
- **Progressive disclosure.** "למה צריך את זה?" (why is this needed?) and the details sit behind a disclosure.
- **Contextual interactions.** Controls appear where they are relevant: an edit next to the value, a retry next to the failure.
- **Line length** under about 70 characters of Hebrew body text; line height about 1.5.
- **Composition is allowed to surprise** when it serves the message: asymmetry, a full-colour surface, a timeline that is the whole screen. At the bold moments.

## §9 Motion and micro-interactions

- **Motion answers an action** and shows **what changed and where it went**: a document flies into the checklist; a counter ticks to its value; a row highlights after an edit. 150–300 ms, ease-out.
- **One orchestrated moment per journey at most**, at the core moment. Never fade-and-slide on every section.
- **Feedback within about 100 ms** for every press. Simulated AI work says **what** it is doing ("בודקת את המסמך…", checking the document…), not a bare spinner.
- **T1:** motion lives in `design.css`. `@keyframes` and `@property` are allowed; their names start with `x-`, and their selectors start with `.vw`. **No script.**
- **Reduced motion:** `prefers-reduced-motion: reduce` shows the final state at once. Information conveyed by motion is also conveyed by text or state.
- **Screenshots are taken after the motion ends** (Koral, round 5). An empty chart or a number mid-count in a screenshot is re-captured.

## §10 States are designed, not defaulted

| State | Must say | Must offer |
|---|---|---|
| **Empty** | What will be here, and why it matters | The first action, with a small illustration: an invitation, not a void |
| **Loading or working** | What is happening, and roughly how long | A skeleton in the shape of the result; cancel where possible |
| **Needs review or partial** | What is done and what is missing, specifically | The single next step |
| **Error** | What happened and how to fix it, in plain language. Errors don't apologize and are never vague. | A recovery action next to the error; what the person entered is kept |
| **Success** | What was done, with the same verb as the action ("שליחה" → "נשלח", send → sent) | What happens next, and when; a receipt or reference; the simulation label |
| **Completion** | The journey's outcome, with a moment of warmth (an illustration belongs here) | What the person can do now: download, track, or talk to a person |

## §11 Devices and responsive behaviour

**Decided before anything is designed** ([SKILL.md §4a](../SKILL.md)): which device each actor needs, mobile, desktop or both. The rules for deciding, and the responsive patterns, are in [product-types.md](product-types.md): "המכשיר" and "רספונסיבי". The layout changes by the device's pattern; it is never shrunk. On a design canvas (§15), the core-moment screens of an actor who needs both devices sit side by side, one artboard per device.

## §12 Anti-patterns: refuse unless the brief earns them

**Generic** (a default that shows up whatever the subject is):

| Anti-pattern | Instead |
|---|---|
| Generic admin dashboard: four charts and a KPI row when the person needs one answer | Answer the question. One status, one next step. |
| A navigation sidebar by reflex | Navigation only if there are several destinations to choose between |
| Repetitive card grids (icon, heading, text, times six) as the page structure | Vary the form by content: a list, a timeline, a comparison, a single focus |
| A traditional enterprise form as the default experience | A conversation that asks, prefills and offers answers ([03 §4](03-conversational-visual-ui.md)) |
| Generic chatbot layout: bubbles only, text only | Conversation that renders components and changes the state ([03](03-conversational-visual-ui.md)) |
| Generic AI-generated look: purple-to-blue gradients, glass and blur, cream and serif with a terracotta accent, near-black with an acid accent | The IGDS base, its blue range, and the venture's world |
| Template chrome: a small label above every heading, meta strings joined with dots, "→" on every button, monospace as costume | Delete it. Structure only where it carries information. |
| Arbitrary gradients, coloured glow, decorative blur | Flat surfaces and tones. Depth from one shadow scale. |
| Cards nested in cards; a side-stripe border on rounded boxes | One radius family, a flat hierarchy |
| Badges and icons beside every word; emoji as icons | One icon set, one stroke. An icon supports a word. |
| Fake metrics ("94% satisfaction") presented as findings | Plausible sample data, labelled once per screen ([visual-craft.md §1](visual-craft.md)) |
| Placeholder content ("Lorem", "טקסט כאן") or an `X` where a value belongs | The team's microcopy, verbatim, and plausible sample data |
| Decorative visualizations with no user value | A visualization only if it answers a question faster than text |
| Light grey text on white; everything centred, the same size, the same weight | Contrast at AA; start-aligned; a deliberate scale |
| Smiling stock people, clip art, mixed illustration styles | One drawn style, or a real photograph of the thing itself |

**Timid** (correct, and forgettable):

| Anti-pattern | Instead |
|---|---|
| The core moment looks like every other screen | The strongest treatment on the path (§5) |
| Everything is a white card on a pale-blue background | Tones and depth from the blue range; one deep surface at the core moment |
| "Bold" means a bigger font | Composition, visualization, transformation, imagery. One display number at most. |
| An illustration on every screen | One per screen at most, where it explains or warms |
| A context colour washed over the whole product | Context colour where it means something ([visual-craft.md §2](visual-craft.md)) |
| The values appear only in the copy | Each value has a visible design move (§2) |

## §13 Words are design material

- **Plain, professional Hebrew**, written the way an Israeli professional would write it: short sentences, the service's words, not translated English ("מאפשר למשתמש לבצע", enables the user to perform).
- **The voice follows the values.** A value of "לא לבד" (not alone) gives a warm, accompanying voice; "שקיפות" (transparency) gives a voice that always says why.
- **Actions say exactly what happens** ("שליחת הבקשה", send the request; not "אישור", OK). The same verb follows through: button → toast → receipt.
- **Address people inclusively:** the plural or a neutral form ("שאלו", ask; "ספרו", tell).
- **Errors** name the problem and the fix. **Empty states** invite action. **No filler, no hype, no exclamation marks.**
- **The team's wording is verbatim.** Copy the team didn't write is written in the same voice, only where the screen cannot work without it.

## §14 The creativity check: before the build, and on the rendered screens

Run it on the plan at step 4, and again on the screenshots at step 9. A "no" sends you back to §5 for the core moment, once in a timed step.

1. **The story test:** after the demo, what would someone tell a friend about this service? If the answer is "a nice form", it is not there yet.
2. **The screenshot test:** given only the core moment's screenshot, could someone name the service and its value?
3. **The swap test:** swap in another service's name. If the design still fits, it is not this venture's yet.
4. **The novelty test:** is there at least one thing a senior designer has not seen in a government service?
5. **The DNA test:** does every bold move trace to a DNA line (§2)? Does every product value have a visible expression?
6. **The DS test:** is IGDS recognizable at once? Remove the bold moments: does a clean IGDS screen remain?
7. **Remove one accessory.**

## §15 A design canvas: explore wide, refine together (a pilot)

> Source: Ariel's directive, 2026-12-29, not in the repo: implement the proposal to use Claude Design as a complement to the prototype, not a replacement. The facts below come from the official documentation, read on 2026-12-29: the Claude Code artifacts page (https://code.claude.com/docs/en/artifacts), the commands page (https://code.claude.com/docs/en/commands) and the support article "Get started with Claude Design" (https://support.claude.com/en/articles/14604416-get-started-with-claude-design); and from the Design and Design System types' own instructions. Details are in [06](06-source-library.md).
> **Status: a pilot, written 2026-12-29. Not yet run. Hebrew and RTL on the canvas are not documented: they are checked in the pilot.**

**What it is.** Claude Design is a canvas of live artboards on claude.ai: several screens side by side, which can be played as a clickable prototype. People edit an artboard directly, leave comments, and send a comment to Claude with `@claude`. In Claude Code it starts with `/design <brief>`; where the session has artifact tools, a canvas is an artifact made from the Design type. It starts private to its maker. Each artboard exports as PNG, PDF or HTML, the whole canvas as a ZIP of its source files, and "Hand off to Claude Code" continues it in code. **It has no version history.**

**Its place in the kit:**
- **The prototype stays the deliverable.** On Day 5 that is `Prototype.html` from the template (T1). The canvas never replaces it, and the day's flow does not change.
- **The canvas is for what the template does badly:** many alternatives side by side, both devices side by side, and a designer editing by hand.
- **It is optional.** Use it only where the tool is available; the playbook stays usable without it.

### When to use it
1. **Divergence on the core moment** (§5): the Safe, Bold and Unexpected treatments as three artboards with the same content. The chosen one is then built in the prototype.
2. **Both devices** (§11): the core-moment screens, one artboard per device, to check that the pattern changes by device and is not shrunk.
3. **A style tile** (§6–§7): one artboard that shows the thesis at a glance: the blue tones, the context colour, the type scale, the display number, the signature component, one illustration. The team and the designer react to it before the screens.
4. **"העיצוב חלש — תשפר"** (the design is weak, improve it): two or three alternatives for the weak moment on a canvas, before `design` changes.
5. **After the day, with the designer:** the designer refines on the canvas and comments with `@claude`. A correction that recurs goes back into [product-types.md](product-types.md), and a signature that works into [07](07-signature-moments.md) (the loop in [SKILL.md §8](../SKILL.md)).

**Not in a timed step.** In Day 5 task 5, in the break, the three treatments stay three lines in the log. The canvas comes after the day, or in a run with no time box.

### How
- **Ask first, unless asked.** Create a canvas only when the person asked for one, or the invoking process says so; otherwise offer it in one line. It starts private. Sharing it is the person's decision.
- **The same content rules as the prototype:** the screen brief's screens, actions and wording, verbatim; sample data by [visual-craft.md §1](visual-craft.md); no new screen, action or sentence. An artboard that explores an alternative says so in its title.
- **Hebrew and RTL:** `lang="he"` and `dir="rtl"` on each artboard's root, and the rules in [rtl.md](rtl.md). Look at every artboard after it is written.
- **The IGDS base:** the system rules in [visual-craft.md](visual-craft.md) hold on the canvas too. Fonts load only from Google Fonts (Rubik and Assistant are there) or as uploaded files.
- **A design system in Claude Design:** if the organization has an IGDS design system there, use it. On 2026-12-29 there is none. Build one only from licence-safe sources: the IGDS 3.0 Figma file (CC BY 4.0) and the kit's rules. **Never sync or upload the IGDS code packages** (`@igds/core-web`, `@igds/icons`, `@igds/tokens`) without the IGDS owners' written approval: their licence is missing or "TBD" ([04 §2](04-gov-il-design-system.md)). `/design-sync` is documented for React design systems, and the IGDS kit is web components, so test it before relying on it.
- **Choose on the canvas, build in the prototype.** The decision, what was compared, and the canvas link go into the log (section 7).

### Saving it in the venture's repo
1. **The link** goes into the design decisions log: its header and section 7. The canvas is where people edit.
2. **The source files:** read through the artifact tools, or exported by hand (Export › Entire project, a ZIP), and saved as they are under `01-ימים/05-Design-Sprint/תוצרים/claude-design/<canvas-name>/`.
3. **Exports of the chosen artboards** (PNG or PDF; HTML for a view that stands alone, since the `.dc.html` sources need the canvas) go into `.../claude-design/<canvas-name>/exports/`.
4. **Commit at fixed points**, asking first each time: at the end of Day 5, and after the designer's refinement. The canvas keeps no versions, so the repo's commits are its history.
- Never in the repo: the review's working screenshots.

### Measuring the pilot
Run it on one venture. Build the prototype from the same brief with and without the canvas exploration, and score both on the scorecard ([05 §7](05-build-and-polish.md)), the creativity check (§14) included. Record the result in the log. The team decides whether the canvas becomes part of the flow.
