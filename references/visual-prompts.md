# Visual Prompts

Use these rules when generating cover image prompts, structure image prompts, or image-direction notes.

## Universal Rules

- Use 16:9 WeChat-friendly composition unless the user requests another format.
- Do not put the full article headline into the image.
- Keep text sparse: short tags, product names, dates, step labels, or visual labels only.
- Keep the lower 35-40% visually clean for WeChat title overlays and preview crops.
- Prefer readable Chinese labels in the top half.
- Use clear product, tool, workflow, document, terminal, or screenshot signals instead of generic stock-photo atmosphere.
- Avoid secrets, app IDs, access tokens, customer data, and private screenshots unless explicitly provided and safe to use.
- Use the user's owner profile, domain, brand palette, visual identity, and forbidden visuals when provided.
- If no brand identity is provided, choose a restrained palette that matches the topic family rather than copying any example product category.

## Generic Owner / Brand / Creator Cover Prompt Template

```text
16:9 WeChat cover image, polished Chinese editorial style.
Publisher context: <creator, brand, product, service, community, team, newsletter, or domain>.
Theme: <article topic, reader decision, framework, case, or debate>.
Visual: <domain-specific scene, object, workflow, board, screen, document, map, cards, or symbolic composition>.
Short labels only: <3-8 short Chinese/English tags>.
Style: <brand palette or topic-matched editorial style>. Keep lower 35-40% clean.
Do not include the full article title. Avoid clutter, tiny text, generic stock-photo composition, or unsupported logos.
```

## Generic Structure Prompt Template

```text
16:9 WeChat structure image, clean readable layout.
Show <framework/checklist/decision tree/comparison/role map/timeline>.
Chinese title: <short framework title, not the full article headline>.
Labels: <short labels from the article's decision asset>.
Bottom note: <one concise action or boundary>.
Use mobile-friendly typography, strong spacing, and the user's brand/domain style if provided.
```

## Product / Brand / Service Cover Prompt Template

```text
16:9 WeChat cover image, clean Chinese SaaS editorial style.
Theme: <product, service, workflow, decision, or scene>.
Visual: <product screen, document, card, phone, workflow, scene, tool, or category signal>.
Short Chinese labels only: <3-8 short labels>.
Use <brand/category/style> palette. Keep lower 35-40% clean.
Do not include the full article title. Avoid clutter, tiny text, or stock-photo composition.
```

Palette selection:

- Use the user's brand palette first.
- If no brand palette is provided, choose by domain and mood: calm professional, clean SaaS, warm education, high-contrast technology, community editorial, or service/commerce friendly.
- Keep palette choices reusable for the user's content system.

Utility-topic palette examples:

- print / file order / checklist: slate, neutral, light gray, small orange or green accent.
- image to PDF / clarity: light teal, white, document preview, check mark.
- image format conversion: blue, utility SaaS, format cards.
- large PDF / sending: teal, file card, send arrow, compression/split/merge path.
- fake extension / file cannot open: slate, warning-like but not alarmist, file card.

Recent cover prompt examples:

```text
Light teal WeChat cover image, clean SaaS editorial style. Theme: image to PDF clarity check. Show a document preview card with readable lines, check mark, and short Chinese phrases: 图片转 PDF, 先查清晰度, 原图, 小字, 页边, 预览. Avoid full article title.
```

```text
Blue WeChat cover image, clean utility SaaS style. Theme: image format conversion decision. Show WEBP converting into JPG and PNG cards. Chinese phrases: 图片格式, 先看用途再转, JPG, PNG, WEBP, 平台限制. Avoid full article title.
```

Reusable utility direction examples:

- file extension: `文件打不开`, `先别急着改后缀`, `来源`, `大小`, `真实格式`, `再决定转换`.
- large PDF: `PDF 太大`, `别只想着硬发`, `先删重复页`, `再拆关键页`, `需要时再合并`, `最后预览发送`.
- print checklist: `打印前 30 秒`, `先过 5 个检查点`, `格式`, `顺序`, `页数`, `大小`, `有效期`.
- print order: `打印前先固定顺序`, `别让对方猜文件顺序`, `分散文件 -> 先转 PDF`, `多个 PDF -> 再合并`, `打印前 -> 预览页序`.

## Product / Brand / Service Structure Prompt Template

```text
16:9 WeChat structure image, white or very light background.
Show <number> step/checklist/comparison cards.
Chinese title: <short decision framework title>.
Card labels: <short labels>.
Bottom note: <one concise decision sentence>.
Use readable mobile-friendly typography, strong spacing, and no full article headline.
```

Recent structure prompt examples:

```text
WeChat structure image, 16:9, white background, four-step checklist cards. Chinese text: 转 PDF 前的 4 个清晰度信号, 小字可读, 来源是原图, 页边完整, 适合打印, 第一手测试：先转最差的一张，放大看小字.
```

```text
WeChat structure image, 16:9, white background, three comparison cards for JPG, PNG, WEBP. Chinese text: JPG / PNG / WEBP 选择表, 照片 / 普通图, 截图 / 透明图, 网页轻量图, 第一手测试：先转 1 张，再上传到目标平台.
```

Reusable structure patterns:

- 4-step judgment flow: look at source -> file size -> real format -> then convert.
- path decision: needs only pages -> split; files scattered -> merge; too many images -> delete duplicates; still too large -> compress or change channel.
- five-point checklist: format opens -> order correct -> pages complete -> size sendable -> link valid.
- merge decision: same material -> order first -> merge PDF -> preview -> send.

## AI / Developer Cover Prompt Template

```text
16:9 WeChat editorial technology cover image.
Theme: <AI/developer tool event or risk>.
Visual: <terminal, agent workflow, system map, repo card, policy brief, model access, screenshot comparison>.
Short labels only: <English/Chinese tags>.
Style: <blue-white tech / dark editorial / infra blueprint / policy red / OSS green>.
Keep lower 35-40% clean. Do not include the full article headline.
```

Style mapping:

- OpenAI / Cursor / Codex / Agent infrastructure: infra-blueprint, blue/teal, clean white or blueprint system map.
- Claude / Anthropic model access, safety, platform control: dark editorial, white text, orange/purple accent.
- US policy / chips / compute / export control: red-black policy brief.
- open-source AI / GitHub / arXiv / Hugging Face: green-black developer signal.
- prompt injection / terminal secret risk: blue-white or dark terminal security, red blocked action, clear "data is not instruction" signal.

Recent AI safety cover direction:

```text
16:9 technical editorial cover. Background blue-white or dark terminal grid. Show a terminal/tool-output panel with a harmless loading task, a red injected command line, and a blocked secret-exfiltration badge. Short labels: AI Agent Security, Prompt Injection, DATA IS NOT INSTRUCTION, BLOCKED. Keep lower 35-40% clean. Do not include the full article headline or any real secret.
```

## AI / Developer Structure Prompt Template

```text
16:9 structure image for a developer WeChat article.
Show a system map or decision flow: <steps>.
Use readable labels, not paragraphs.
Highlight the blocking point / decision point.
Use the style mapped to the story category.
```

Recent AI safety structure direction:

```text
Show the chain: Task -> Terminal Output -> Injection -> Secret Exfiltration Risk -> Blocking Point. Add three bottom checks: check domains/deps/diffs, least privilege/approval, treat odd output as suspect. Use no real credentials.
```

## Expert / Education / Community Prompt Patterns

Expert framework cover:

```text
16:9 WeChat editorial cover image. Theme: <expert framework or method>. Visual: clean whiteboard or annotated matrix with 3-5 labeled blocks. Short labels: <method tags>. Style: warm professional or brand palette. Keep lower 35-40% clean. No full headline.
```

Education/tutorial cover:

```text
16:9 WeChat cover image. Theme: <learning outcome or how-to>. Visual: step cards, notebook, screen, worksheet, or practice board. Short labels: <step tags>. Style: clear, friendly, readable. Keep lower 35-40% clean.
```

Community discussion cover:

```text
16:9 WeChat cover image. Theme: <shared debate or scenario collection>. Visual: comment cards, role cards, small discussion board, or scenario map. Short labels: <reader roles or options>. Style: calm editorial, community-oriented, not salesy. Keep lower 35-40% clean.
```

Expert/community structure image:

```text
16:9 WeChat structure image. Show <framework / role map / diagnostic checklist / voting options>. Use concise labels, not paragraphs. Highlight the action the reader should take: comment, save, discuss, try one step, or compare their current approach.
```

## Screenshot Variant Rules

When the article uses real screenshots:

- Use screenshots as evidence, not decoration.
- Add short captions that explain the decision point.
- Do not crop out the part that proves the claim.
- Redact paths, tokens, names, keys, internal URLs, or private files.
- In HTML, put screenshots in WeChat-safe table cards with a small label such as `现场记录 01`.
