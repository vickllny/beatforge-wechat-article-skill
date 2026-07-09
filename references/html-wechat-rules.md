# WeChat HTML Rules

Use these rules before writing or editing HTML intended for WeChat Official Account paste or draft creation.

## Required Shell

Use table/td wrappers for padded and background areas:

```html
<table role="presentation" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="width:100%;border-collapse:collapse;background:#ffffff;">
  <tbody>
    <tr>
      <td bgcolor="#ffffff" style="background:#ffffff;padding:18px 10px;">
        <!-- article content -->
      </td>
    </tr>
  </tbody>
</table>
```

Why: WeChat may sanitize semantic wrappers. Backgrounds on `body`, `section`, `article`, or high-level `div` can disappear from blank padded areas after paste. Put critical backgrounds on `table` / `td` and include both `bgcolor` and inline `background`.

## Required Checks

Each HTML file must:

- include a style identifier comment near the top, such as `<!-- style: infra-blueprint -->`.
- use inline styles.
- avoid `section` / `article` as the primary layout shell.
- avoid duplicate in-body `<h1>` because WeChat has a separate title field.
- reference local article-package assets before any upload step.
- use the cover image as the first image and structure image as the second image when both exist.
- keep cover and structure images at 16:9 (default 1200x675); the validator warns on other ratios.
- never leak the internal `核心判断` / `Core judgment` label into the HTML (the validator rejects it in HTML and Markdown).
- keep table, tbody, tr, and td tags balanced.

## Lists And Tables

Simple bullet or numbered lists:

- Use normal `p` or `div` paragraph lines.
- Keep marker and text in the same paragraph.
- Do not turn simple lists into two-column marker/content tables.

Decision/comparison/data tables:

- Render as stacked card tables, not Markdown-style multi-column tables.
- Each original row becomes one card.
- The first column becomes the card title.
- Other columns become label/value lines.
- Use `border:1px solid #fff;` on card tables to avoid odd WeChat border artifacts.

Sources block:

- Render each source as its own small source-card table.
- Put source name and URL on separate lines.
- Use `word-break:break-all; overflow-wrap:anywhere;` for long URLs.
- Do not put long URLs in a narrow bullet-list row.

## Product CTA

Only include a CTA when the article brief asks for conversion or provides a product/service/action. Keep the brand name, QR asset, contact method, and CTA copy configurable.

Use patterns like:

```text
👉 扫码立即体验 <产品/服务>
👉 添加客服，领取 <资料/方案/试用>
👉 点击/扫码了解 <课程/工具/活动>
👉 预约一次 <咨询/演示/诊断>
```

Optional QR/contact asset:

```text
<article-package>/assets/<brand-or-campaign>-qrcode.png
```

Relative paths:

```html
<img src="assets/<brand-or-campaign>-qrcode.png" alt="<品牌/活动二维码>">
```

Do not add a CTA to news, tutorials, analysis, evaluation, or strategy articles unless the user explicitly asks for a conversion block or sponsor/product placement.

## Visual Style Markers

Use descriptive style markers:

```html
<!-- style: product-solution-<slug> -->
<!-- style: wechat-blue-tech -->
<!-- style: infra-blueprint -->
<!-- style: news-editorial-dark -->
<!-- style: policy-brief-red -->
<!-- style: oss-signal-green -->
```

## Final Acceptance

Before delivery:

- run the validator script from this skill.
- inspect failures instead of weakening the check.
- if browser rendering is needed because layout changed, use a local preview and screenshot; for pure text/icon/prompt changes, validator and diff are enough.
