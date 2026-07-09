---
name: beatforge-wechat-article-skill
description: Generate high-value Chinese WeChat Official Account articles for any creator, brand, product, team, or topic system with configurable owner profiles, audience profiles, reusable style presets, custom style sets, cover/structure image prompts, WeChat-ready inline HTML, and package validation. Use when drafting or rewriting WeChat articles for technology, product, SaaS, business, education, workplace, expert IP, community, AI news, developer tools, Codex/Cursor/Claude Code topics, or any custom audience/style combination.
---

# BeatForge WeChat Article Skill

Use this skill to turn a topic, source note, experiment record, product feature, creator idea, audience profile, content plan, or rough draft into a shareable WeChat article package with:

- Chinese Markdown article copy.
- WeChat paste-compatible HTML.
- cover and structure image prompts or local image assets.
- a verification pass with `scripts/validate_article_package.py`.

## Workflow

1. Build the content owner profile and article brief first. If the user supplies a filled `templates/brief.template.yaml`, use it directly; otherwise capture or infer the same fields:
   - owner profile: creator, brand, product, service, community, team, newsletter, or custom domain.
   - topic and publishing goal.
   - audience profile: tech, product, business, office/user scenario, developer-tool user, or custom.
   - style profile: one preset, multiple presets, or custom style rules.
   - content pillars, recurring columns, examples to imitate, and examples to avoid, if supplied.
   - evidence/source material and claim level.
   - product/service/CTA, if any. The article may also be non-commercial.
   - required outputs: Markdown, HTML, cover prompt, structure prompt, draft package, or validation only.
2. Classify the article before drafting:
   - product, SaaS, brand, service, or utility article.
   - AI news / developer workflow article.
   - Codex, Cursor, Claude Code, Copilot, MCP, or coding-agent evaluation article.
   - Visual prompt only, HTML restyle only, or validation only.
3. Read the relevant references:
   - Always read `references/style-system.md` before selecting or combining audience/style profiles.
   - Always read `references/editorial-rules.md` before writing or rewriting article copy.
   - Read `references/visual-prompts.md` before producing cover, structure, screenshot-comparison, or image-generation prompts.
   - Read `references/html-wechat-rules.md` before producing or editing WeChat HTML.
4. Ask only for missing information that changes correctness:
   - factual claims without source material.
   - evaluation/comparison claims without baseline and metrics.
   - ambiguous target audience when style depends on it and no safe default exists.
   - product CTA or conversion goal when the user explicitly asks for a conversion article but gives no product/action.
   Otherwise proceed with the closest preset and state the assumption in the final notes.
5. Apply the hard gates:
   - Do not publish unsupported better/worse/faster/cheaper claims about tools or models without a baseline, target, reproducible task, and recorded metrics.
   - Do not expose secrets, credentials, internal customer data, or private local files in prompts, images, screenshots, articles, or sources.
   - Do not automatically publish, mass-send, or schedule-send. Draft-box creation, if available, must stop at draft creation.
6. Produce a package, not just a draft, when the user asks for a deliverable:
   - `<slug>.md`
   - `<slug>.html`
   - `assets/<slug>-cover.png` or a cover prompt ready for image generation
   - `assets/<slug>-structure.png` or a structure prompt ready for image generation
   - optional editable sources under `source-images/`
7. Validate the package before claiming completion:

```bash
python3 <skill-dir>/scripts/validate_article_package.py <package-dir> --kind product
python3 <skill-dir>/scripts/validate_article_package.py <package-dir> --kind ai-news
python3 <skill-dir>/scripts/validate_article_package.py <package-dir> --kind generic
```

`<skill-dir>` is this skill's install path: `.agents/skills/beatforge-wechat-article-skill` for a Codex project install, `.claude/skills/beatforge-wechat-article-skill` for a Claude Code project install, or `${CLAUDE_SKILL_DIR}` inside a running Claude Code skill.

Optional flags:

- `--require-cta`: only pass validation when conversion CTA wording is present. CTA is optional by default, so add this only for a conversion article that must ship a CTA.
- `--partial`: allow a partial deliverable (Markdown-only, HTML-only, prompt-only, or restyle). Skips forced md/html pairing, cover/structure image, and source checks. Drop it for the final full-package check.
- Compliance is checked by default: ad-law absolute/superlative terms (广告法极限词) and WeChat inducement wording surface as non-fatal `WARN` lines. Review each warning and rewrite unless it is provably qualified. Add `--strict` to fail the run on any warning, or `--no-compliance` to skip the check.
- Cover/structure images are checked for 16:9 (warns if off). Add `--image-size 1200x675` to require an exact size (fails if the image differs). The check only reads local PNG/GIF/JPEG dimensions via stdlib.

`--kind` controls source and structure-image checks: every kind still requires a cover image in the full package, but only `--kind ai-news` requires a structure image and a sources reference.

Run the script's own self-test after editing it: `python3 <skill-dir>/scripts/test_validate_article_package.py`.

## Task Routing

### Configurable Audience And Style

Use `references/style-system.md` to select the audience profile and style preset.

Accepted user controls:

```text
owner_profile: creator / brand / product / service / community / team / newsletter / custom
audience: tech / product / business / office-worker / student-parent / developer-tool-user / custom
style: technology-judgment / product-solution / efficiency-comparison / scenario-story / case-review / tutorial-checklist / evaluation-report / custom
style_set: primary=<preset>, secondary=<preset>, avoid=<style traits>
content_pillars: <recurring themes, columns, topic boundaries>
cta_library: <optional product/service/contact/subscribe/community actions>
custom_style: tone, opening, structure, evidence, decision asset, forbidden moves, visual direction
```

When the user provides a custom audience or style, use it for the current task. Do not permanently modify this skill unless the user explicitly asks to update the skill.

The skill has no built-in default product. Treat any product, creator, community, or domain supplied by the user as runtime configuration.

### Product, SaaS, Brand, And Service Articles

Use for any product, SaaS, service, course, tool, consulting offer, local business, personal brand, or utility workflow.

- Frame every article as `a current change + the reader's decision`.
- Make the article reduce decision cost, not just introduce a feature.
- Include one portable decision asset: checklist, comparison table, suitable/unsuitable boundary, workflow, first-step test, or "when to use / when not to use".
- Include a product CTA only when the brief asks for conversion or provides a product/service/action.
- Keep brand-specific CTA copy, QR paths, and product names configurable from the brief; never hard-code one product as the default.
- Avoid irrelevant technical detail, exaggerated marketing, and long PRD-style explanations.

### Expert, Education, Community, And Non-Commercial Articles

Use when the user wants to publish ideas, methods, personal IP, newsletter-style analysis, community discussion, teaching content, or industry observations without a direct product CTA.

- Make the author's viewpoint explicit, but separate evidence from opinion.
- Use a concrete reader problem, decision, misconception, or change as the article spine.
- Include one reusable asset: mental model, checklist, framework, example, lesson list, Q&A block, or discussion prompt.
- End with a useful reader action: save, comment with a scenario, try a method, join a discussion, or compare their own workflow.
- Do not force a conversion block when the brief is educational, community-oriented, or purely editorial.

### AI News And Developer Articles

Use for OpenAI, Anthropic, Claude Code, Codex, Cursor, GitHub Copilot, MCP, AI IDEs, agent frameworks, model access, infrastructure, and developer workflow stories.

- Start from source-backed facts and concrete dates.
- Write from the perspective of programmers, AI developers, technical leads, independent builders, or developer-tool users.
- The article must answer what the reader should change, avoid, test, replace, or prepare.
- Include at least one portable asset: decision table, checklist, workflow, before/after example, evaluation table, prompt, or risk boundary.
- Do not add product CTA or QR blocks by default unless the user asks for conversion or sponsorship placement.

### Cover And Structure Prompts

Use `references/visual-prompts.md` to produce prompts. Always enforce:

- 16:9 WeChat-friendly composition.
- no full article headline inside the image.
- sparse text: short tags, feature names, dates, or visual labels only.
- lower 35-40% kept clean for WeChat title overlays and card crops.
- visual style matched to the article family.

### HTML Packaging

Use `references/html-wechat-rules.md`. The browser preview is not enough; design for WeChat editor paste behavior.

Required HTML properties:

- inline styles.
- `table` / `td` wrappers for visible background and padded areas.
- style identifier comment near the top.
- no duplicate in-body H1.
- no `section` / `article` primary layout shell.
- local images only before any WeChat upload step.

## Portability

This folder is a standard Agent Skill. It can be shared as-is.

- Codex repository install: copy to `.agents/skills/beatforge-wechat-article-skill/`, then invoke as `$beatforge-wechat-article-skill`.
- Codex user install: copy to `$HOME/.agents/skills/beatforge-wechat-article-skill/`.
- Claude Code project install: copy to `.claude/skills/beatforge-wechat-article-skill/`, then invoke as `/beatforge-wechat-article-skill`.
- Claude Code user install: copy to `$HOME/.claude/skills/beatforge-wechat-article-skill/`.

Keep `SKILL.md`, `references/`, `scripts/`, and `agents/openai.yaml` together when distributing the skill. `agents/openai.yaml` is optional for Claude Code but useful for Codex app metadata.
