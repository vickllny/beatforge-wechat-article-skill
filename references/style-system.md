# Style System

Use this file to configure the content owner, audience, style, and generation flow before writing a WeChat article.

## Content Owner Profile

Create or infer this profile before drafting when the user wants a reusable content system, series, or style pack. For one-off articles, keep it brief.

```text
owner type: creator / brand / product / service / community / team / newsletter / custom
domain:
offer or purpose:
reader groups:
content pillars:
recurring columns:
trust assets: experience / cases / screenshots / sources / data / product flow / interviews
CTA library: subscribe / comment / join community / try product / contact / download / book / none
house tone:
visual identity: palette, symbols, image style, forbidden visuals
forbidden claims:
examples to imitate:
examples to avoid:
```

Rules:

- Treat the owner profile as runtime configuration supplied by the user, not as part of the skill itself.
- A product is optional. Many users will publish expert analysis, education, community discussions, or personal IP without a product CTA.
- If the owner has a product/service, keep the product name, QR path, slogan, contact method, and CTA copy configurable per task.
- If the owner has no product/service, use save/comment/share/community/discussion actions instead of forcing conversion.

## Article Brief

Build this brief before drafting. Infer safe defaults when possible; ask only when missing information would create a wrong or unsupported article.

```text
content owner profile:
topic:
publishing goal: inform / convert / teach / compare / evaluate / warn / collect comments
audience profile:
style profile:
source material:
evidence type: official source / screenshot / experiment / product flow / user scenario / case
claim level: observation / judgment / evaluation / recommendation
product or CTA:
required outputs: md / html / cover prompt / structure prompt / package / validation
constraints: words, tone, forbidden claims, source requirements, asset rules
```

Minimum viable brief for a normal article:

- topic.
- target reader.
- what changed or what problem is being solved.
- what decision the reader should make.
- at least one evidence source or scenario.
- desired action: comment, save, share, join discussion, try product, compare tools, or change workflow.

## Article Families

Choose the family before choosing a style preset:

- `product-service`: product, SaaS, service, course, consulting, local business, tool, or workflow with optional conversion.
- `expert-education`: method, framework, tutorial, personal IP, newsletter, teaching, or evergreen knowledge.
- `community-discussion`: debate, reader scenarios, collective experience, open questions, or community growth.
- `news-analysis`: source-backed current event, platform change, release, policy, industry signal, or AI/developer news.
- `case-story`: user story, failure review, workflow accident, customer case, or before/after lesson.
- `evaluation-comparison`: measured test, tool comparison, benchmark, cost calculation, or controlled experiment.

## Audience Profiles

### tech-practitioner

Readers: programmers, AI engineers, DevOps, technical consultants, tool-heavy builders.

Use when:

- the topic affects development workflow, tool choice, model access, APIs, automation, security, or engineering productivity.

Writing rules:

- lead with workflow impact, not broad industry analysis.
- include source links, dates, screenshots, repo/release references, or reproducible task details.
- include a checklist, workflow, comparison table, or risk boundary.
- avoid vague "industry reshaping" claims.

### product-manager

Readers: PMs, founders, operators, growth/product leads.

Use when:

- the topic affects product positioning, feature adoption, user behavior, conversion, retention, or workflow design.

Writing rules:

- lead with user problem and product judgment.
- explain what user behavior changed and which product decision follows.
- include a decision framework, scenario segmentation, or before/after product path.
- avoid engineering-only details unless they change product decisions.

### expert-creator

Readers: people following an expert, newsletter, creator, consultant, teacher, or independent operator.

Use when:

- the topic is a viewpoint, method, framework, lesson, trend interpretation, or field note.

Writing rules:

- lead with the author's useful judgment, not personal branding.
- include experience boundaries: where this method works, where it may fail.
- include a reusable mental model, checklist, Q&A, or example.
- avoid vague life advice and overconfident universal rules.

### community-member

Readers: members of a community, niche interest group, course cohort, user group, or professional circle.

Use when:

- the article should invite discussion, collect scenarios, summarize community experience, or set norms.

Writing rules:

- lead with a shared problem or debate.
- make participation easy with concrete questions.
- include multiple reader roles or use cases.
- avoid one-way preaching.

### business-decision-maker

Readers: bosses, small-business owners, team leads, department managers.

Use when:

- the topic affects cost, risk, tool procurement, team workflow, vendor choice, or process control.

Writing rules:

- lead with risk, cost, efficiency, or management decision.
- translate technical details into operational consequences.
- include a "use now / wait / avoid" boundary.
- avoid long tool tutorials.

### office-worker

Readers: office staff, admin, finance, HR, sales, teachers, print-shop users.

Use when:

- the article solves file handling, PDF, image, print, reporting, reimbursement, contract, or daily work problems.

Writing rules:

- lead with a familiar scene.
- keep language non-technical.
- give direct steps, checklists, and "first try this" advice.
- include product CTA only when the article is product/conversion oriented.

### student-parent

Readers: students, parents, teachers, school-office users.

Use when:

- the scene involves homework images, study material, applications, printing, certificates, class groups, or learning files.

Writing rules:

- lead with daily pain and urgency.
- avoid enterprise or developer language.
- include simple steps and mistake prevention.
- make the ending invite concrete file scenarios.

### developer-tool-user

Readers: Codex, Claude Code, Cursor, Copilot, MCP, AI IDE, and agent-workflow users.

Use when:

- the article discusses coding agents, AI IDEs, automation, tool safety, model/tool comparison, or workflow design.

Writing rules:

- distinguish product fact, observation, and evaluation.
- never make better/worse/faster/cheaper claims without experiment data.
- include prompt, workflow, risk checklist, or evaluation table.
- explain what the reader should try, avoid, or change tomorrow.

### custom

Use the user's supplied profile directly. Capture:

```text
reader identity:
reader pain:
reader sophistication:
what they trust:
what they dislike:
desired action:
tone boundaries:
```

## Style Presets

### technology-judgment

Best for: AI news, developer tools, security stories, platform changes.

Shape:

```text
sharp judgment title -> change signal -> why old assumption fails -> evidence -> workflow impact -> decision checklist -> comment prompt -> sources
```

Tone: dense, media-style, evidence-first, practical.

Decision asset: checklist, workflow, comparison table, risk boundary.

Visual direction: blue-white tech, infra blueprint, dark terminal, policy brief, or OSS signal depending on topic.

### product-solution

Best for: product/service articles, feature education, conversion content, SaaS, local services, courses, tools, utility workflows.

Shape:

```text
scene pain -> why old method is troublesome -> product path -> 3-5 steps -> suitable scenarios -> CTA
```

Tone: rational, practical, light product-manager perspective.

Decision asset: first-step test, step card, suitable/unsuitable list.

Visual direction: clean SaaS editorial, product scene, document/card workflow.

### expert-framework

Best for: personal IP, expert articles, education content, consulting methods, evergreen knowledge.

Shape:

```text
counter-intuitive observation -> why common advice is incomplete -> author's framework -> example -> boundary -> reader action
```

Tone: clear, opinionated, useful, not self-mythologizing.

Decision asset: mental model, checklist, diagnostic questions, method card, Q&A.

Visual direction: editorial framework, annotated whiteboard, notebook, matrix, or clean teaching diagram.

### community-discussion

Best for: community posts, reader collection, debate, user scenarios, course/cohort/user-group articles.

Shape:

```text
shared problem -> 2-4 reader positions -> what can be agreed on -> open question -> participation prompt
```

Tone: conversational, grounded, scenario-rich.

Decision asset: voting options, scenario list, role map, discussion questions.

Visual direction: discussion board, comment cards, role cards, community map, calm editorial layout.

### efficiency-comparison

Best for: traditional method vs tool method, SEO/growth topics, workflow optimization.

Shape:

```text
current low-efficiency scene -> traditional method pain -> tool method -> comparison table -> actual process -> time/effort conclusion -> CTA/comment
```

Tone: analytical and direct.

Decision asset: old/new table, cost/time comparison, decision matrix.

Visual direction: side-by-side comparison, strong labels, card/table layout.

### scenario-story

Best for: social sharing, Xiaohongshu-like utility scenes, life/work file stories.

Shape:

```text
specific scene -> frustration -> natural solution -> experience -> tips -> related scenes -> low-threshold comment
```

Tone: natural, concrete, lightly emotional, less instructional.

Decision asset: tips, mistake list, "my process" timeline.

Visual direction: real scene, phone/file screenshots, conversation-like modules.

### case-review

Best for: failure stories, prompt injection, print/file-order mistakes, workflow accidents, lessons learned.

Shape:

```text
what went wrong -> chain of causes -> actual risk/loss -> blocking or recovery point -> checklist -> what to do next
```

Tone: calm, reflective, practical.

Decision asset: root-cause chain, recovery checklist, prevention list.

Visual direction: timeline, attack chain, before/after, warning card.

### tutorial-checklist

Best for: how-to articles, first-time user guidance, procedural topics.

Shape:

```text
when to use -> prerequisites -> steps -> common mistakes -> quick self-check -> CTA/comment
```

Tone: clear, patient, mobile-readable.

Decision asset: step list, checklist, "30-second check".

Visual direction: numbered cards, flow chart, checklist cover.

### evaluation-report

Best for: coding-agent or tool comparison with real data.

Shape:

```text
conclusion -> experiment setup -> process -> result table -> failure modes -> suitable/unsuitable -> reproducibility notes
```

Tone: measured, explicit, skeptical of hype.

Decision asset: metrics table, cost table, prompt, acceptance checklist.

Visual direction: lab report, benchmark table, repo/task card.

Do not use this preset unless source data and baseline are available.

### custom

Use when the user supplies a desired style. Capture it as:

```text
style name:
tone:
opening pattern:
section shape:
evidence style:
decision asset:
ending pattern:
forbidden patterns:
visual direction:
```

## Combining Multiple Styles

Use one primary style and at most one secondary style.

Examples:

- `primary=technology-judgment, secondary=case-review`: AI security incident with a concrete story and checklist.
- `primary=product-solution, secondary=efficiency-comparison`: SaaS conversion article with old/new table.
- `primary=expert-framework, secondary=tutorial-checklist`: expert IP article that gives a reusable method and steps.
- `primary=community-discussion, secondary=scenario-story`: community article that invites concrete reader scenarios.
- `primary=scenario-story, secondary=tutorial-checklist`: life-scene article that ends with usable steps.
- `primary=evaluation-report, secondary=technology-judgment`: measured coding-agent comparison with a sharper media opening.

Rules:

- Keep the structure from the primary style.
- Borrow only one or two devices from the secondary style.
- Do not mix incompatible voices, such as warm story narration plus aggressive ranking claims without data.
- If style conflict appears, prioritize reader clarity and evidence integrity.

## Normal Generation Flow

1. Brief:
   - restate owner profile, audience, style, topic, source/evidence, output target.
2. Angle:
   - write the change, reader relevance, decision question, core judgment.
3. Evidence:
   - list available sources, screenshots, experiment data, product flow, or scenario proof.
4. Outline:
   - choose the primary style structure and story-specific headings.
5. Draft:
   - write Chinese article copy with short paragraphs and one portable decision asset.
6. Visuals:
   - generate cover and structure prompts from `visual-prompts.md`.
7. HTML:
   - if requested, generate WeChat-safe inline HTML from `html-wechat-rules.md`.
8. Validation:
   - run the package validator and fix failures.
9. Handoff:
   - report changed files, validation commands, remaining risks.

## Missing Information Defaults

If audience is missing:

- developer/tool/news topic -> `tech-practitioner`.
- Codex/Cursor/Claude Code topic -> `developer-tool-user`.
- SaaS utility/PDF/image/office topic -> `office-worker`.
- product strategy topic -> `product-manager`.
- expert method/newsletter/creator topic -> `expert-creator`.
- community discussion or reader collection topic -> `community-member`.

If style is missing:

- source-backed AI/tool/news -> `technology-judgment`.
- utility product conversion -> `product-solution`.
- old method vs new method -> `efficiency-comparison`.
- personal incident/failure -> `case-review`.
- practical how-to -> `tutorial-checklist`.
- expert method or evergreen framework -> `expert-framework`.
- community scenario collection -> `community-discussion`.

If sources are missing:

- write only scenario/product copy that does not require factual claims, or ask for sources.
- for current news or tool comparisons, ask for sources or browse current official sources when allowed/required by the host agent.
