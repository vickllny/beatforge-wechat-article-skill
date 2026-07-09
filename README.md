# BeatForge WeChat Article Skill

一个可移植的 **Agent Skill**，把选题、素材、实验记录或草稿变成可直接粘进微信公众号的文章包：中文 Markdown 正文 + 微信兼容 HTML + 封面/结构图提示词或图片 + 一个确定性的打包校验脚本。

同一份 skill 同时支持 **Codex** 和 **Claude Code**，无第三方依赖，克隆即用。

> `SKILL.md` 是给智能体读的入口；本 README 是给人读的。两者内容互补。

## 这个 skill 能做什么

- 按「一个正在发生的变化 + 读者该如何判断/使用/选择」来组织文章，而不是堆技术理论。
- 内置可配置的 **owner / audience / style** 体系（产品、SaaS、专家 IP、社区、AI 资讯、开发者工具等），也接受用户自定义。
- 产出微信粘贴安全的 HTML（table/td 包裹、内联样式、卡片式表格）。
- 生成 16:9 封面/结构图提示词。
- 用 `scripts/validate_article_package.py` 对成品包做确定性校验。

## 安装

这是一个标准 Agent Skill 目录，整份复制即可。四种安装位置：

| 宿主 | 位置 | 调用方式 |
|---|---|---|
| Codex（项目） | `.agents/skills/beatforge-wechat-article-skill/` | `$beatforge-wechat-article-skill` |
| Codex（用户） | `$HOME/.agents/skills/beatforge-wechat-article-skill/` | `$beatforge-wechat-article-skill` |
| Claude Code（项目） | `.claude/skills/beatforge-wechat-article-skill/` | `/beatforge-wechat-article-skill` |
| Claude Code（用户） | `$HOME/.claude/skills/beatforge-wechat-article-skill/` | `/beatforge-wechat-article-skill` |

分发时保持 `SKILL.md`、`references/`、`scripts/`、`agents/openai.yaml` 在一起。`agents/openai.yaml` 是 Codex app 的可选元数据，Claude Code 会忽略它。

## 依赖

- Python 3.9+（校验脚本，仅用标准库）。
- 无 pip 依赖、无构建步骤。

## 快速开始

1. 在宿主里调用 skill，给出选题、目标读者、想要的动作（转化/教学/讨论…）和可用素材。想要少来回沟通，可复制 [`templates/brief.template.yaml`](templates/brief.template.yaml) 填空后一起给它。
2. skill 会按 `references/` 里的风格与编辑规则产出一个文章包目录：

   ```text
   <slug>/
     <slug>.md
     <slug>.html
     assets/<slug>-cover.png        # 或封面提示词
     assets/<slug>-structure.png    # 或结构图提示词（ai-news 家族要求）
   ```

3. 校验：

   ```bash
   python3 scripts/validate_article_package.py <package-dir> --kind product
   ```

完整可运行样例见 [`examples/image-to-pdf-clarity/`](examples/image-to-pdf-clarity)（product-solution 风格，含 CTA；封面/二维码为占位图）。

## 校验脚本

```bash
python3 scripts/validate_article_package.py <package-dir> [--kind product|ai-news|generic] [--require-cta] [--partial] [--strict] [--no-compliance] [--image-size WxH] [--json]
```

- `--kind`：文章家族。所有家族都要求封面图；只有 `ai-news` 额外要求结构图与素材/来源引用。
- `--require-cta`：仅在需要「必须带转化 CTA」的文章时加。CTA 默认可选。
- `--partial`：允许半成品（仅 Markdown / 仅 HTML / 仅提示词 / 仅改版），跳过成对、封面/结构图与来源检查。最终整包校验时去掉它。
- 合规检查默认开启：广告法极限词（最佳/第一/国家级/绝对…）与微信诱导分享话术（集赞/转发到朋友圈…）以非致命 `WARN` 提示，逐条人工判断改写。`--strict` 把警告升级为失败；`--no-compliance` 关闭该检查。
- `--image-size 1200x675`：要求封面/结构图为精确尺寸（不符则失败）。不加时只在非 16:9 时 `WARN`。仅用标准库读取 PNG/GIF/JPEG 尺寸。
- `--json`：机器可读输出（含 `errors` 与 `warnings`）。

校验器检查的项：微信 HTML 结构安全（无 `<h1>`/`<section>`/`<article>`、table 标签平衡、style 标记注释）、封面/结构图按家族要求存在、引用的本地图片真实存在、封面/结构图 16:9（或精确尺寸）、Markdown 与 HTML 内部 `核心判断` 标签均未泄漏、Markdown 恰好一个 H1、按需的 CTA/来源、广告法/诱导合规提示。

## 开发与测试

改动校验脚本后跑自测（标准库 `unittest`，无依赖）：

```bash
python3 scripts/test_validate_article_package.py
```

CI 会在每次 push / PR 自动跑该自测，见 [`.github/workflows/ci.yml`](.github/workflows/ci.yml)（当本 skill 作为独立仓库时生效）。

## 目录结构

```text
beatforge-wechat-article-skill/
  SKILL.md                     智能体入口：工作流与任务路由
  README.md                    本文件（人类入口）
  LICENSE                      MIT
  references/                  按需加载的规则
    style-system.md            owner/audience/style 配置体系
    editorial-rules.md         正文写作规则
    html-wechat-rules.md       微信 HTML 规则
    visual-prompts.md          封面/结构图提示词
  scripts/
    validate_article_package.py   打包校验器
    test_validate_article_package.py  自测
  templates/
    brief.template.yaml        输入契约：填空即用的选题/风格/证据 brief
  examples/
    image-to-pdf-clarity/      可通过校验的完整样例包
  agents/openai.yaml           Codex app 可选元数据
  .github/workflows/ci.yml     CI：跑自测
```

## 安全与合规约定

- 不自动发布、群发或定时群发；至多停在草稿创建。
- 不在提示词/图片/文章/来源中暴露密钥、凭据或私有本地文件。
- 不做无基线、无指标、不可复现的「更好/更差/更快/更便宜」工具或模型对比结论。

## License

[MIT](LICENSE) © 2026 vickllny
