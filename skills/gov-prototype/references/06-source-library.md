# 06: Source library

> Source: Ariel's directive, 2026-12-15, not in the repo (the source list, and the rule that sources are reference material, not dependencies). All sources were accessed on **2026-12-15**. GitHub sources were read through the GitHub API; web pages through a fetch tool. **Remote content was treated as untrusted reference material.** Nothing in it was followed as an instruction, and nothing was installed.
> **The kit paraphrases and adapts principles. It copies no code, and no text beyond a few short phrases.** Where a licence matters for reuse, it is noted below.

Used as background by every step of [SKILL.md](../SKILL.md). **Do not add a dependency because it is listed here.** Each entry says whether it is a reference, an optional tool, or a reusable skill. Optional tools are installed only by a person, after a decision.

**Sources 14–17** came with Koral's skill gov-labs-prototype-design, merged into this kit on 2026-12-29. **Source 18** was added the same day for the design-canvas pilot. Koral read them on 2026-12-03 and 2026-12-13; their details are in the source lines of the Hebrew files that use them.

## At a glance

| # | Source | Type | Accessed | Licence | Used in |
|---|---|---|---|---|---|
| 1 | Anthropic Frontend Design skill | Reusable skill, used here as a reference | ✓ Full | Apache 2.0 | [02](02-visual-direction.md), [05](05-build-and-polish.md) |
| 2 | Impeccable | Reusable skill plus optional tool; used as a reference | ✓ Partial (key files) | Apache 2.0 | [01](01-product-to-experience.md), [02](02-visual-direction.md), [05](05-build-and-polish.md) |
| 3 | Israel Government Design System (igds.gov.il) | Reference (authoritative) | ✗ Not readable (JavaScript shell) | Not stated on the site; the Figma file is CC BY 4.0 ([the IGDS standard](../../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md)) | [04](04-gov-il-design-system.md) |
| 4 | Har Hayeda design-system guide | Reference | ✓ Full (landing page) | Not stated | [04](04-gov-il-design-system.md) |
| 5 | GOV.UK, using, adapting and creating patterns | Reference | ✓ Full | Open Government Licence v3.0 | [01](01-product-to-experience.md), [04](04-gov-il-design-system.md) |
| 6 | Microsoft HAX Toolkit, AI guidelines | Reference | ✓ Full (guidelines and library) | Not shown on the pages read | [03](03-conversational-visual-ui.md), [05](05-build-and-polish.md) |
| 7 | Google People + AI Guidebook | Reference | ✓ Index plus 4 chapters (one truncated) | CC BY-NC-SA 4.0 | [03](03-conversational-visual-ui.md) |
| 8 | Vercel AI SDK | Reference; optional library for authorized T2 builds | ✓ Landing plus 2 docs pages | Apache 2.0 (repo LICENSE) | [03](03-conversational-visual-ui.md) |
| 9 | assistant-ui, generative UI | Reference; optional React library | ✓ Full page | MIT (repo licence) | [03](03-conversational-visual-ui.md) |
| 10 | Google A2UI | Reference; optional framework | ✓ README | Apache 2.0 | [03](03-conversational-visual-ui.md) |
| 11 | Playwright MCP | Optional tool | ✓ README | Apache 2.0 | [05](05-build-and-polish.md) |
| 12 | WCAG 2.2 | Reference standard | ✓ Partial (verbatim to 1.2.6; the rest through a summary) | W3C Document License | [04](04-gov-il-design-system.md), [05](05-build-and-polish.md) |
| 13 | Claude Code Skills docs | Reference (the skill format) | ✓ Partial (verbatim start; the rest through a summary) | Not stated | [SKILL.md](../SKILL.md) structure |
| 14 | IGDS Early Access v0.2 (a local package: `IGDS-UI-GUIDE.md`, `IGDS-TOKENS.md`, guideline cards, compositions, examples, checker) | Reference (authoritative, when present) | ✓ By Koral, locally | **No distribution licence: not in the playbook**, and its code is never loaded in a published page ([04 §2a](04-gov-il-design-system.md)) | [visual-craft.md](visual-craft.md), [product-types.md](product-types.md), [04 §1](04-gov-il-design-system.md) |
| 15 | ui-ux-pro-max (Next Level Builder): `ux-guidelines.csv`, the skill, the quick reference | Reference; filtered and translated | ✓ By Koral, 2026-12-03 | MIT | [ux-rules.md](ux-rules.md), [accessibility.md](accessibility.md) |
| 16 | Skills IL: `hebrew-rtl-best-practices`, `israeli-app-code-review` | Reference; distilled and translated, code samples from the source | ✓ By Koral, 2026-12-03 | MIT | [rtl.md](rtl.md) |
| 17 | Skills IL: `israeli-accessibility-compliance` | Reference; the legal data is the source's, not verified against a primary source | ✓ By Koral, 2026-12-03 | MIT | [accessibility.md](accessibility.md) |
| 18 | Claude Design and Claude Code artifacts (the artifacts page, the commands page, the "Get started with Claude Design" support article; the Design and Design System types' instructions) | Optional tool (a pilot) | ✓ Docs read 2026-12-29 | Anthropic product terms | [02 §15](02-visual-direction.md) |

## 1. Anthropic Frontend Design skill

- **URL:** https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md
- **Purpose:** distinctive, intentional visual design that doesn't read as a templated default.
- **Principles taken:**
  - ground the design in the subject's world (its industry, materials and vernacular);
  - a compact token plan (four to six named colours, type roles, a layout concept with ASCII wireframes, principles), **reviewed against the brief and against "would a similar prompt land here?" before coding**;
  - typography as personality, with a deliberate scale;
  - structure is information (numbering only for real sequences);
  - motion sparingly, with one orchestrated moment; motion that answers an action is welcome;
  - the calibration list of traits generated designs cluster around (the cream and serif with terracotta accent; near-black with an acid accent; the broadsheet; the SaaS card kit; template chrome such as eyebrow labels, dot-joined meta strings and "→" on every button);
  - spend boldness in one place; a quality floor (responsive, focus, reduced motion, accessible) built in without announcing it;
  - critique from screenshots; remove one accessory;
  - writing as design (the user's language, specific action verbs, a consistent action name through the flow, errors that direct rather than apologize).
- **Stages:** 4 (direction), 7 (build), 9 (critique).
- **Type:** a reusable skill. Here it is a reference only; the kit doesn't load it.
- **Access:** full text, 71 lines, through the GitHub API.
- **Licence:** Apache 2.0 (`LICENSE.txt` in the skill folder). The kit adapts ideas in its own words. If text is ever copied verbatim, keep the notice and the attribution.

## 2. Impeccable (Paul Bakaus)

- **URL:** https://github.com/pbakaus/impeccable. **Read:** `README.md`, `skill/SKILL.src.md`, and `skill/reference/` files: `craft-floor.md`, `polish.md` and `shape.md` in full; `critique.md` and `critique-rubric.md` in part; the headings of `harden.md`, `audit.md` and `onboard.md`.
- **Purpose:** design vocabulary and quality control for coding agents. Steer (`bolder`, `quieter`, `distill`, `typeset`, `layout`…), review (`critique`, `audit`), finish (`polish`, `harden`, `clarify`, `adapt`, `onboard`), plan (`shape`, `init`).
- **Principles taken:**
  - `shape`: discovery first, and a confirmed brief before code (job and audience, outcome, direction, scope, states, interaction, constraints);
  - visitor modes: Operate versus Experience, to scale ambition;
  - the craft floor: contrast, spacing rhythm, type measure, one authored motion moment, every state, the copy;
  - the "refuse" list: identical card grids, nested cards, the hero-metric template, eyebrow labels, gradient text, decorative glass, side-stripe borders, glyph or emoji icons, theme by habit;
  - critique: two isolated assessments (design review, and detector or browser evidence), Nielsen heuristics scored, a cognitive-load checklist with at most four options, P0–P3 severity, "if a user would contact support it is at least P1";
  - polish: triage order, fix at the narrowest level, and "refinement preserves; redesign replaces";
  - harden: the internationalization checklist, including RTL and logical properties.
- **Stages:** 1, 6 (brief), 7, 9–10.
- **Type:** a reusable skill plus an optional tool: the `npx impeccable` CLI, a deterministic slop detector (`detect`), a design hook, and live mode.
- **Adoption considerations, if a person ever decides to install it:**
  - its hooks run outside model approval and may download an engine binary;
  - it has anonymous telemetry (opt-out with `npx impeccable telemetry off` or `DO_NOT_TRACK=1`);
  - it writes a `.impeccable/` folder;
  - live mode edits local files.

  **The kit installs nothing.** The detector could be a useful optional check in step 8, a team decision.
- **Licence:** Apache 2.0. The README says it started from Anthropic's frontend-design skill.

## 3. Israel Government Design System

- **URL:** https://igds.gov.il/
- **Purpose:** the official design system of Israeli government digital services.
- **Access:** **not readable.** On 2026-12-15 it returned HTTP 200 with a JavaScript shell (about 29 characters, "Building a digital experience"). `https://igds.gov.il/latest/` returned 404. A linked content page (`/4988d5140/p/370cb3-building-a-digital-experience`) was found through Har Hayeda and **not fetched**. **Nothing in this kit is taken from the site.**
- **What the kit uses instead:** the playbook's [IGDS standard](../../../03-ידע/סטנדרטים/מערכת-העיצוב-הממשלתית-IGDS.md), checked in a browser against the official **IGDS 3.0 Figma Community file** (CC BY 4.0) on 2026-12-02. It gives the component catalogue, with tokens not yet verified.
- **Stages:** 4, 7.
- **Type:** reference, and authoritative.
- **Next step (open):** read the site in a real browser session, or ask the system's owners for a token export. See [INTEGRATE.md](../INTEGRATE.md).

## 4. Har Hayeda: the government design-system guide

- **URL:** https://harhayeda.gov.il/guides-digital-transformation/design-system-gov/
- **Purpose:** a Hebrew landing page explaining the government design system.
- **Principles:** adherence to guiding rules so government sites meet the same standards; the design system as a working tool for developers, content editors and designers; strict attention to accessibility and language-adaptation standards. **It names no specific standard, font, colour or logo rule.** It links to the IGDS site, and to related guides (service-design principles, low digital literacy, people with disabilities) that were **not fetched**.
- **Stages:** 4.
- **Type:** reference.
- **Access:** full, HTTP 200.
- **Licence:** not stated on the page.

## 5. GOV.UK: using, adapting and creating patterns

- **URL:** https://www.gov.uk/service-manual/design/using-adapting-and-creating-patterns
- **Purpose:** when to reuse, adapt or create design patterns in government services.
- **Principles:**
  - patterns are evidence-based solutions, used **from the first prototype**;
  - reuse avoids repeated work and known mistakes, and keeps services consistent;
  - adapt or create **only when research shows the existing patterns don't meet user needs**;
  - share what you learn back to the design system.

  The kit applies this as: use IGDS components first; build new ones only where IGDS has none (chiefly conversation patterns); document them as new, for the designer's mapping. The page gives no guidance on testing or documenting new patterns.
- **Stages:** 3, 4, 7.
- **Type:** reference.
- **Access:** full (published 2016, updated 2017).
- **Licence:** Open Government Licence v3.0 (Crown copyright), stated in the footer.

## 6. Microsoft HAX Toolkit: Guidelines for Human-AI Interaction

- **URLs:** https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/ and https://www.microsoft.com/en-us/haxtoolkit/library/
- **Purpose:** 18 evidence-based guidelines (from a 2019 CHI paper) for AI interaction. They cover the initial interaction, the interaction itself, what happens when the AI is wrong, and behaviour over time.
- **The 18 guidelines:**
  1. make clear what the system can do;
  2. make clear how well it can do it;
  3. time services based on context;
  4. show contextually relevant information;
  5. match social norms;
  6. mitigate social biases;
  7. support efficient invocation;
  8. support efficient dismissal;
  9. support efficient correction;
  10. scope services when in doubt;
  11. make clear why the system did what it did;
  12. remember recent interactions;
  13. learn from behaviour;
  14. update and adapt cautiously;
  15. encourage granular feedback;
  16. convey the consequences of user actions;
  17. provide global controls;
  18. notify users about changes.

  The kit condenses the ones a prototype can show in [03 §6](03-conversational-visual-ui.md).
- **Stages:** 3, 5, 9.
- **Type:** reference.
- **Access:** full.
- **Licence or terms:** not shown on the pages read (the "Terms of use" page was not fetched). Paraphrased only.

## 7. Google People + AI Guidebook

- **URL:** https://pair.withgoogle.com/guidebook-v2/chapters
- **Read:** the chapters index, plus Mental Models, Explainability + Trust, Feedback + Control, and Errors + Graceful Failure. The Explainability chapter was truncated near its end, so its summary came from a model extract. Not read: User Needs + Defining Success, and Data Collection + Evaluation.
- **Principles taken:**
  - explain the benefit, not the technology;
  - don't imply human-like understanding;
  - onboard in stages, introducing features when they become relevant;
  - fail gracefully to a non-AI path, with no dead ends;
  - calibrate trust rather than maximize it; say "why" in high-stakes moments;
  - articulate the data sources (scope, reach, removal);
  - choose deliberate confidence displays (categorical, N-best alternatives…);
  - acknowledge feedback and say what it changes;
  - allow editing and resetting;
  - error states say what the AI needs; give a path forward; be human, not machine.
- **Stages:** 3, 5, 9.
- **Type:** reference.
- **Licence:** CC BY-NC-SA 4.0, stated on the chapter pages. **NonCommercial and ShareAlike:** the kit paraphrases the principles and copies no text or figures. Keep it that way in any material distributed outside the programme.

## 8. Vercel AI SDK: generative user interfaces

- **URLs:** https://vercel.com/ai-sdk (a marketing page); https://ai-sdk.dev/docs/ai-sdk-ui/generative-user-interfaces; https://ai-sdk.dev/docs/ai-sdk-ui/chatbot-tool-usage
- **Purpose:** a TypeScript toolkit for AI apps. Its chat UI renders tool calls as components.
- **Principles taken:**
  - a message is typed **parts** (text, or tool-specific parts); the UI switches on the part type and then on its **state**;
  - the states are `input-streaming`, `input-available`, `output-available`, `output-error`, `approval-requested`, `approval-responded` and `output-denied`;
  - a user action inside a rendered component returns a result to the conversation;
  - human approval for gated tools, with a request reason; denial is a distinct state;
  - approvals should be verifiable, because a modified client could fabricate one.

  The kit adapts these as the component lifecycle in [03 §2](03-conversational-visual-ui.md).
- **Stages:** 5, 7.
- **Type:** reference, and an optional library **only** for an authorized T2 build with real AI.
- **Access:** three pages loaded.
- **Licence:** Apache 2.0 (the `vercel/ai` repository's LICENSE, checked through the GitHub API; the landing page shows none).

## 9. assistant-ui: generative UI

- **URL:** https://www.assistant-ui.com/docs/tools/generative-ui
- **Purpose:** a React library for AI chat UIs, with tool UIs and generative UI.
- **Principles taken:**
  - a **fixed vocabulary** of components the model composes from (unknown components are dropped, so the vocabulary is a safety boundary);
  - typed props per component;
  - controls dispatch named actions to a handler registry;
  - `$status` is streaming or done, and components render only once their props are complete unless they opt in to streaming;
  - human tools: the run continues when the person's action returns a value;
  - **an answered prompt locks its controls and shows the submitted values**;
  - `undoable` actions with a short countdown;
  - model-supplied image URLs are untrusted, so restrict their origins;
  - a plain-JSON UI tree that can render elsewhere.
- **Stages:** 5, 7.
- **Type:** reference; an optional React library.
- **Access:** full page.
- **Licence:** MIT (the GitHub repository licence; not shown on the page).

## 10. Google A2UI

- **URL:** https://github.com/google/A2UI
- **Purpose:** an open generative-UI framework. Agents stream UI as **data**, and apps render it with native components (web, Flutter, SwiftUI, Compose…).
- **Principles taken:**
  - UI expressed as data, not executable code;
  - a schema plus a **catalogue of allowed components** enforces the agent's capability boundary;
  - security first: no arbitrary code, and validated inputs and outputs;
  - progressive rendering (streaming);
  - the same agent can drive several surfaces consistently.

  The kit uses this as the rationale for the fixed component vocabulary, and notes that the T1 template's JSON data block already works this way.
- **Stages:** 5.
- **Type:** reference; an optional framework.
- **Access:** the README, through the GitHub API.
- **Licence:** Apache 2.0.

## 11. Playwright MCP

- **URL:** https://github.com/microsoft/playwright-mcp
- **Purpose:** browser automation for LLMs through structured **accessibility snapshots**, with no vision model needed.
- **Relevant capabilities:**
  - tools: `browser_navigate`, `browser_resize`, `browser_snapshot`, `browser_take_screenshot`, `browser_click`, `browser_type`, `browser_press_key`, `browser_fill_form`, `browser_console_messages`, `browser_evaluate`, `browser_emulate_media`, `browser_wait_for`…
  - options: `--viewport-size`, `--headless`, `--isolated` (an in-memory profile);
  - `--caps` for vision, pdf and devtools.
- **Adoption considerations:**
  - it needs Node.js 20 or later;
  - the README states it is **not a security boundary**;
  - for coding agents it suggests the Playwright CLI with skills as more token-efficient.

  For Claude Code, the README's install line is `claude mcp add playwright npx @playwright/mcp@latest`. **A person runs it, if they decide to. The kit never installs it.**
- **Stages:** 8, 10.
- **Type:** optional tool.
- **Access:** the README, through the GitHub API.
- **Licence:** Apache 2.0.

## 12. WCAG 2.2

- **URL:** https://www.w3.org/TR/WCAG22/ (W3C Recommendation, 12 December 2024)
- **Purpose:** the accessibility success criteria. The kit's internal bar is AA.
- **Principles taken:**
  - the criteria new in 2.2: 2.4.11 Focus Not Obscured (Minimum, AA), 2.4.12 (AAA), 2.4.13 Focus Appearance (AAA), 2.5.7 Dragging Movements (AA), 2.5.8 Target Size (Minimum, AA, 24×24 CSS px with exceptions), 3.2.6 Consistent Help (A), 3.3.7 Redundant Entry (A), 3.3.8 Accessible Authentication (Minimum, AA), 3.3.9 (AAA);
  - 4.1.1 Parsing was removed;
  - plus the AA criteria checked in [accessibility.md](accessibility.md).
- **Stages:** 7–9.
- **Type:** reference standard.
- **Access:** the status, the licence line and the list of new criteria were read verbatim; the requirement wording beyond 1.2.6 comes from a summary. **Verify exact wording before quoting.**
- **Licence:** the W3C Document License.
- **Note:** Israel's legal reference is Israeli Standard 5568. Its mapping to WCAG versions was **not** verified here; Skills IL (source 17) reads it as WCAG 2.0 AA with Israeli modifications, and the playbook's prompt cited 2.1 AA. The internal bar is 2.2 AA plus those modifications ([accessibility.md](accessibility.md)).

## 13. Claude Code Skills documentation

- **URL:** https://code.claude.com/docs/en/skills
- **Purpose:** the skill format.
- **Applied in this kit:**
  - project skills live at `.claude/skills/<name>/SKILL.md`;
  - YAML frontmatter with `name` (defaults to the folder name) and `description` (the trigger, truncated in the listing at about 1,536 characters together with `when_to_use`);
  - optional `argument-hint`, with arguments in `$ARGUMENTS`;
  - keep SKILL.md under about 500 lines, with detail in reference files linked from SKILL.md;
  - put the most important instructions near the top (after compaction, only the start of an invoked skill is kept).

  Outside Claude Code (uploads, the API), only `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools` are accepted. So the full SKILL.md here uses only `name` and `description`, and only the Claude Code pointer adds `argument-hint`.
- **Playbook convention, which wins on location:** content lives in `skills/<name>/`, and `.claude/`, `.kiro/` and `.agent/` hold short pointer `SKILL.md` files ([README](../../../README.md)).
- **Stages:** the kit's structure.
- **Type:** reference.
- **Access:** the start was read verbatim; the frontmatter and arguments sections came from a summary (re-check exact field behaviour in the docs).

## 18. Claude Design and Claude Code artifacts

- **URLs:** https://code.claude.com/docs/en/artifacts (sections "Draft a design canvas", "Sync a design system from your repository", "Availability", "Page constraints") · https://code.claude.com/docs/en/commands (`/design`, `/design-sync`) · https://support.claude.com/en/articles/14604416-get-started-with-claude-design
- **Purpose:** a canvas of live artboards for exploring alternatives side by side, both devices, a style tile, and the designer's refinement ([02 §15](02-visual-direction.md)).
- **Taken:** `/design <brief>` makes a canvas artifact, private until shared; exports per artboard as PNG, PDF or HTML, and the whole canvas as a ZIP of its sources; "Hand off to Claude Code"; no version history; fonts only from Google Fonts or uploads (the artifacts' content policy). `/design-sync` publishes a React design system from the current repository as a Design System artifact, read-only afterwards, and records it in `.design-sync/artifact.json` and `config.json`; content is stored on Anthropic-operated infrastructure, visible to the organization's members and those it is shared with.
- **Not documented** (checked 2026-12-29): Hebrew and RTL on the canvas, the token formats `/design-sync` accepts, Figma import, a pull of designs back into a repository, and licensing for a third-party or government design system.
- **Stages:** 4, and after the day.
- **Type:** optional tool, a pilot. Availability depends on the plan and on the organization's artifact settings.
