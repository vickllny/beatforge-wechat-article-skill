# Editorial Rules

Use these rules after selecting an audience profile and style preset from `style-system.md`.

The skill is not limited to one fixed voice, product, or business model. It supports reusable presets and user-supplied custom owner profiles, audiences, and styles. Keep the selected owner profile, audience, style, evidence level, and desired reader action visible in your working brief while drafting.

## Owner-First Rule

Every article belongs to the user's content system, not to this skill's examples.

Before drafting, identify:

```text
Who is publishing:
Why they publish:
Who should read:
What the reader should gain:
What action is appropriate:
What should never be claimed:
```

Then choose the article family:

- product/service article: conversion is allowed when the brief provides a product, offer, or CTA.
- expert/education article: teach a method, framework, or judgment; no forced CTA.
- community article: invite scenarios, discussion, voting, or shared experience.
- news/analysis article: use sources and dates; no unsupported claims.
- case/story article: extract lessons from a concrete scenario.
- evaluation/comparison article: require baseline, metrics, and reproducible setup.

## Core Method

Default framing:

```text
one current change + why it matters to the reader + how the reader should decide / use / choose
```

Internal prewriting fields:

```text
The change:
Why it matters to the reader:
The decision question:
What the reader should do next:
The core judgment:
```

Do not publish the internal label `核心判断` / `Core judgment`. Convert it into a natural opening, scene hook, counter-intuitive sentence, or question.

Quality gate:

- If the article only introduces a feature or repeats news facts, rewrite it.
- If the reader cannot tell what to do differently after reading, rewrite it.
- If there is no evidence, scenario, screenshot, workflow impact, or failure mode, add one.
- If there is no portable decision asset, add one.
- If the ending has only generic "欢迎留言", replace it with a concrete scenario-based comment prompt.
- If multiple articles in one batch expose the same visible section labels, rewrite the headings.

## Product, SaaS, Brand, And Service Articles

Positioning:

```text
specific product/service + scenario solution + light conversion
```

The goal is not technical explanation. The goal is:

```text
reader sees a familiar scenario -> understands the judgment -> knows whether to try the product, service, workflow, or next action
```

Default article flow:

```text
scene change -> why it affects the reader -> old-way pain -> product/service path -> example/steps -> decision framework -> CTA or concrete comment prompt
```

Common reader groups can be anything supplied by the user, for example:

- office workers
- students
- parents
- teachers
- HR/admin/finance/sales
- print-shop users
- founders/operators
- course learners
- community members
- consumers comparing services
- developers or technical buyers
- people handling the workflow, product, service, or life/work scenario named in the brief

Preferred title angles:

- change + judgment
- conflict + real test
- scene + choice
- old assumption failing
- reader group + benefit

Portable title patterns:

- `<场景痛点>，真正要先判断的是 <决策点>`
- `<读者群体> 别急着 <旧动作>，先看 <判断表/清单/边界>`
- `<旧方法> 还能用，但 <新限制/新场景> 下要换一种做法`
- `<产品/服务/方法> 适合谁？先用这几个问题判断`
- `不是所有人都需要 <方案>，但这几类场景会很省事`

Utility-topic examples:

- `图片转 PDF 后变糊？多半是这一步错了`
- `图片 JPG、PNG、WEBP 怎么互转？先看这张判断表`
- `文件名后缀对了还是打不开？后缀骗了你`
- `PDF 文件太大怎么发出去`
- `打印店把 20 个文件印错顺序，源头是文件没合并`
- `打印前自查清单：格式、顺序、页数、大小、有效期`

Required content devices:

- "先判断..." sentence early in the article.
- one checklist, comparison table, path table, or first-step test.
- short paragraphs, normally <= 3 lines.
- natural product insertion: introduce the product/service only after the reader has accepted the judgment.
- CTA only when the brief provides a product, service, QR asset, contact path, trial path, or conversion goal.

Do not use:

- technical principle explanations.
- code, architecture, model, or AI terms for product utility articles.
- exaggerated marketing promises.
- visible production fields such as `核心判断`.

Three writing modes:

- Product solution: concrete problem -> traditional method pain -> product/service path -> 3-5 steps -> usage expansion -> CTA.
- Efficiency comparison: old way vs tool way -> comparison table -> workflow demo -> time/effort difference -> CTA.
- Scenario story: real-life scene -> frustration -> natural solution -> tips -> related scenes -> CTA.

## Expert, Education, Community, And Non-Commercial Articles

Positioning:

```text
useful viewpoint + reader decision/behavior change + reusable method
```

Default article flow:

```text
specific observation -> why common understanding is incomplete -> framework/method -> example -> boundary -> concrete reader action
```

Use when the brief is about:

- creator or expert IP.
- newsletter-style analysis.
- education, course, learning, or coaching.
- community discussion and scenario collection.
- personal or team methodology.
- industry observation without direct conversion.

Preferred content devices:

- mental model.
- diagnostic questions.
- checklist.
- Q&A block.
- example and counterexample.
- discussion/voting options.
- "works when / fails when" boundary.

Ending patterns:

- Ask readers to comment with one concrete scenario.
- Ask readers to save a checklist or try one step.
- Ask readers to compare the framework with their current workflow.
- Invite discussion or community participation only when the brief asks for it.

Do not:

- force a product block.
- invent a personal story for the author.
- turn the article into generic motivational advice.
- claim domain expertise, credentials, client results, revenue, medical/legal/financial outcomes, or proprietary data unless the brief provides evidence.

## AI News And Developer Articles

Write for programmers, AI developers, technical leads, independent builders, AI IDE users, and developer-tool builders.

Source priority:

```text
official sources -> developer sources -> reputable media -> community reaction
```

For breaking or high-heat topics, community posts can discover leads but are not enough. Cross-check with official pages, release notes, repositories, screenshots, timestamps, or reputable reporting.

Default article shape:

```text
judgment-first title
scene or change hook
what changed and why it matters
workflow impact
evidence and dates
decision asset
risk boundary or next action
specific comment prompt
sources
```

Tone:

- Chinese.
- media-style, sharp, dense, judgment-first.
- practical developer perspective, not neutral global tech digest.
- strong but defensible; evidence before conclusion.

Avoid:

- generic "what happened" summaries.
- empty hype.
- broad national or industry strategy unless it directly changes developer choices.
- better/worse/faster/cheaper claims without an experiment baseline and measured result.

## Coding-Agent Evaluation Gate

Applies to Codex, Cursor, Claude Code, GitHub Copilot, MCP, AI IDEs, coding-agent frameworks, model/tool comparisons, and cost/reliability claims.

Hard rule:

```text
No primary source -> do not write.
No verifiable fact -> do not make a judgment.
No real validation, cost calculation, or structured comparison -> do not call it an evaluation.
No baseline and target -> do not claim better, worse, cheaper, faster, or more stable.
Not reproducible -> label it as an observation, not a conclusion.
```

Required experiment fields before evaluation claims:

- repository or fork.
- commit SHA and clean git state.
- exact task prompt.
- acceptance standard.
- baseline and target.
- model/tool version when available.
- permissions, network rule, timeout, retry rule.
- completion time, success/failure, verification result.
- human intervention count.
- cost/token estimate when available.
- failure type and unrelated-diff risk.

Evaluation article order:

1. conclusion first: who performed better and why.
2. setup: task, repository, baseline, target, acceptance standard.
3. process: what the agent did, where it needed help, where it failed.
4. data table: time, success rate, cost, interventions, verification.
5. abnormal behavior or failure mode.
6. decision: suitable scenarios, unsuitable scenarios, first step, risk boundary.

## Recent AI Agent Safety Pattern

Use this pattern for prompt-injection, tool-output, terminal, secret, or agent permission stories:

- open with a concrete task that looked harmless.
- show the attack chain in plain language.
- separate data from instruction.
- name the blocked dangerous action.
- give a user checklist: domains, dependencies, diffs, permissions, secrets, odd output.
- end with a specific comment prompt about which commands should require approval.

Example angle:

```text
AI helped with a loading modal, but the real story is how it classified a malicious tool output as data instead of an instruction.
```
