#!/usr/bin/env python3
"""Validate a WeChat article package generated with this skill."""

from __future__ import annotations

import argparse
import json
import re
import struct
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse


IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
TAG_NAMES = ("table", "tbody", "tr", "td")
CTA_PATTERN = re.compile(r"扫码|试用|体验|咨询|预约|购买|下载|联系|领取|了解|报名")

# Advertising-law (广告法第九条) absolute/superlative terms that need a
# qualification or rewrite. Matched as exact substrings so ordinary words like
# "最难/最小/最先" do not trip. These surface as warnings, not hard failures.
FORBIDDEN_SUPERLATIVES = (
    "最佳", "最好", "最优", "最优秀", "最强", "最先进", "最高级", "最高端",
    "最便宜", "最低价", "最划算", "最受欢迎", "最流行",
    "第一品牌", "全国第一", "全球第一", "世界第一", "销量第一", "排名第一", "行业第一",
    "国家级", "世界级", "顶级", "顶尖", "王牌", "领导品牌", "领袖品牌",
    "独一无二", "绝无仅有", "史无前例", "前无古人", "空前绝后", "绝对",
    "百分之百", "纯天然", "万能", "包治", "根治", "永久",
    "一劳永逸", "立竿见影", "秒杀",
)

# WeChat platform rules discourage inducing shares/likes/follows in article body.
INDUCEMENT_TERMS = (
    "集赞", "集齐", "分享到朋友圈", "转发到朋友圈", "转发本文", "转发本条",
    "点赞得", "点赞后", "关注得", "转发领", "转发抽", "诱导分享",
)


def compliance_warnings(path: Path, text: str) -> list[str]:
    """Non-blocking compliance hints: ad-law superlatives + WeChat inducement."""
    warnings: list[str] = []
    for term in FORBIDDEN_SUPERLATIVES:
        if term in text:
            warnings.append(f"{path}: 广告法极限词风险：“{term}”（无资质证明请改写）")
    for term in INDUCEMENT_TERMS:
        if term in text:
            warnings.append(f"{path}: 微信诱导分享/关注风险：“{term}”")
    return warnings


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{path}: file must be UTF-8") from exc


def is_remote_src(src: str) -> bool:
    parsed = urlparse(src)
    return parsed.scheme in {"http", "https", "data"}


def normalize_src(src: str) -> str:
    return unquote(src.split("#", 1)[0].split("?", 1)[0]).strip()


def resolve_local_ref(base_file: Path, ref: str) -> Path:
    return (base_file.parent / normalize_src(ref)).resolve()


def html_image_sources(html: str) -> list[str]:
    return re.findall(r"<img\b[^>]*\bsrc=[\"']([^\"']+)[\"']", html, flags=re.I)


def markdown_image_sources(markdown: str) -> list[str]:
    return re.findall(r"!\[[^\]]*\]\(([^)]+)\)", markdown)


def count_opening_tags(html: str, tag: str) -> int:
    return len(re.findall(rf"<{tag}\b", html, flags=re.I))


def count_closing_tags(html: str, tag: str) -> int:
    return len(re.findall(rf"</{tag}>", html, flags=re.I))


def check_local_images(base_file: Path, refs: list[str], errors: list[str]) -> None:
    for ref in refs:
        clean = normalize_src(ref)
        if not clean:
            errors.append(f"{base_file}: empty image reference")
            continue
        if is_remote_src(clean):
            errors.append(f"{base_file}: remote/data image reference is not portable before upload: {ref}")
            continue
        target = resolve_local_ref(base_file, clean)
        if not target.exists():
            errors.append(f"{base_file}: missing image asset: {ref}")
        elif target.suffix.lower() not in IMAGE_EXTENSIONS:
            errors.append(f"{base_file}: image reference has unexpected extension: {ref}")


def _jpeg_dimensions(data: bytes) -> tuple[int, int] | None:
    i, n = 2, len(data)
    while i + 9 < n:
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        # Start-Of-Frame markers carry the real dimensions (skip DHT/DAC/RST/DRI).
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
        i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
    return None


def image_dimensions(path: Path) -> tuple[int, int] | None:
    """Return (width, height) for PNG/GIF/JPEG using stdlib only, else None."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        return struct.unpack(">II", data[16:24])
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return int.from_bytes(data[6:8], "little"), int.from_bytes(data[8:10], "little")
    if data[:2] == b"\xff\xd8":
        return _jpeg_dimensions(data)
    return None


def check_cover_structure_dims(
    base_file: Path,
    refs: list[str],
    required_size: tuple[int, int] | None,
    errors: list[str],
    warnings: list[str],
) -> None:
    """Cover/structure images should be 16:9; --image-size adds an exact check."""
    for ref in refs:
        clean = normalize_src(ref)
        if not clean or is_remote_src(clean):
            continue
        target = resolve_local_ref(base_file, clean)
        if not target.exists():
            continue
        dims = image_dimensions(target)
        if dims is None:
            continue
        w, h = dims
        if not h:
            continue
        if required_size and (w, h) != required_size:
            errors.append(
                f"{base_file}: cover/structure image {ref} is {w}x{h}, "
                f"expected {required_size[0]}x{required_size[1]}"
            )
        elif abs(w / h - 16 / 9) > 0.02:
            warnings.append(f"{base_file}: cover/structure image {ref} is {w}x{h}, not 16:9")


def validate_html(
    path: Path,
    kind: str,
    errors: list[str],
    warnings: list[str],
    *,
    require_cta: bool = False,
    partial: bool = False,
    check_compliance: bool = True,
    required_size: tuple[int, int] | None = None,
) -> None:
    html = read_text(path)
    lower = html.lower()

    if "<!-- style:" not in lower:
        errors.append(f"{path}: missing style identifier comment")
    if re.search(r"<h1\b", html, flags=re.I):
        errors.append(f"{path}: must not render duplicate in-body h1")
    if re.search(r"<section\b|<article\b", html, flags=re.I):
        errors.append(f"{path}: section/article layout shell is not WeChat-paste safe")
    if "核心判断" in html or "Core judgment" in html:
        errors.append(f"{path}: visible internal core-judgment label must be removed")

    for tag in TAG_NAMES:
        opened = count_opening_tags(html, tag)
        closed = count_closing_tags(html, tag)
        if opened != closed:
            errors.append(f"{path}: unbalanced <{tag}> tags: opened {opened}, closed {closed}")

    image_refs = html_image_sources(html)
    # Always verify that referenced images resolve to local, portable assets.
    check_local_images(path, image_refs, errors)

    # Full-package image expectations. A cover is expected for every complete
    # WeChat article; a structure image is only mandated for the ai-news family
    # (daily packages that require both). Partial deliverables (prompt-only,
    # HTML restyle, drafts) relax these so intentionally incomplete work passes.
    if not partial:
        if not [ref for ref in image_refs if "-cover." in ref]:
            errors.append(f"{path}: cover image is not referenced")
        if kind == "ai-news" and not [ref for ref in image_refs if "-structure." in ref]:
            errors.append(f"{path}: structure image is not referenced")

    # Cover/structure images must be 16:9 (WeChat crop); --image-size adds exact.
    art_refs = [ref for ref in image_refs if "-cover." in ref or "-structure." in ref]
    check_cover_structure_dims(path, art_refs, required_size, errors, warnings)

    # CTA is optional by editorial rules; enforce it only when explicitly asked.
    if require_cta and not CTA_PATTERN.search(html):
        errors.append(f"{path}: CTA wording required but not found")
    if kind == "ai-news" and re.search(r"扫码立即|立即体验|预约咨询|添加客服", html):
        errors.append(f"{path}: AI/developer article should not include product CTA by default")

    if check_compliance:
        warnings.extend(compliance_warnings(path, html))


def validate_markdown(
    path: Path,
    kind: str,
    errors: list[str],
    warnings: list[str],
    *,
    require_cta: bool = False,
    partial: bool = False,
    check_compliance: bool = True,
) -> None:
    markdown = read_text(path)
    headings = re.findall(r"^#\s+", markdown, flags=re.M)
    if len(headings) != 1:
        errors.append(f"{path}: expected exactly one Markdown H1, found {len(headings)}")
    if "核心判断" in markdown or "Core judgment" in markdown:
        errors.append(f"{path}: visible internal core-judgment label must be removed")

    # Body copy may legitimately carry no inline image (the cover lives in HTML),
    # so only verify that any image it does reference resolves locally.
    check_local_images(path, markdown_image_sources(markdown), errors)

    if require_cta and not CTA_PATTERN.search(markdown):
        errors.append(f"{path}: CTA wording required but not found")
    if kind == "ai-news" and not partial and not re.search(r"素材|参考|来源|Sources?", markdown, flags=re.I):
        errors.append(f"{path}: AI/developer Markdown should include sources or material references")

    if check_compliance:
        warnings.extend(compliance_warnings(path, markdown))


def validate_package(
    package_dir: Path,
    kind: str,
    *,
    require_cta: bool = False,
    partial: bool = False,
    check_compliance: bool = True,
    required_size: tuple[int, int] | None = None,
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    if not package_dir.exists():
        return [f"{package_dir}: package directory does not exist"], warnings
    if not package_dir.is_dir():
        return [f"{package_dir}: package path must be a directory"], warnings

    html_files = sorted(package_dir.glob("*.html"))
    md_files = sorted(package_dir.glob("*.md"))
    # A complete package pairs Markdown with HTML. Partial deliverables allow
    # md-only or html-only output; only an empty directory is an error there.
    if partial:
        if not html_files and not md_files:
            errors.append(f"{package_dir}: no article files (.md/.html) found")
    else:
        if not html_files:
            errors.append(f"{package_dir}: no HTML files found")
        if not md_files:
            errors.append(f"{package_dir}: no Markdown files found")

    md_by_stem = {path.stem: path for path in md_files}
    html_by_stem = {path.stem: path for path in html_files}
    for html_path in html_files:
        if not partial and html_path.stem not in md_by_stem:
            errors.append(f"{html_path}: missing matching Markdown file")
        validate_html(
            html_path, kind, errors, warnings,
            require_cta=require_cta, partial=partial, check_compliance=check_compliance,
            required_size=required_size,
        )

    for md_path in md_files:
        if md_path.name.endswith("image-prompts.md"):
            continue
        if not partial and md_path.stem not in html_by_stem:
            errors.append(f"{md_path}: missing matching HTML file")
        validate_markdown(
            md_path, kind, errors, warnings,
            require_cta=require_cta, partial=partial, check_compliance=check_compliance,
        )

    return errors, warnings


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Validate a WeChat article package.")
    parser.add_argument("package_dir", type=Path, help="Directory containing article .md/.html files and assets/")
    parser.add_argument(
        "--kind",
        choices=("product", "ai-news", "generic"),
        default="generic",
        help="Article family; controls source checks and whether a structure image is required.",
    )
    parser.add_argument(
        "--require-cta",
        action="store_true",
        help="Require conversion CTA wording (CTA is optional by default per editorial rules).",
    )
    parser.add_argument(
        "--partial",
        action="store_true",
        help="Allow partial deliverables: md-only or html-only, no forced pairing, cover/structure, or sources.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat compliance warnings (ad-law / inducement wording) as failures.",
    )
    parser.add_argument(
        "--no-compliance",
        dest="check_compliance",
        action="store_false",
        help="Skip ad-law / WeChat inducement wording checks.",
    )
    parser.add_argument(
        "--image-size",
        metavar="WxH",
        help="Require cover/structure images to be exactly this size, e.g. 1200x675 (default: only warn if not 16:9).",
    )
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON result.")
    args = parser.parse_args(argv)

    required_size: tuple[int, int] | None = None
    if args.image_size:
        match = re.fullmatch(r"\s*(\d+)\s*[xX]\s*(\d+)\s*", args.image_size)
        if not match:
            parser.error(f"--image-size must look like WxH, got: {args.image_size}")
        required_size = (int(match.group(1)), int(match.group(2)))

    errors, warnings = validate_package(
        args.package_dir.resolve(),
        args.kind,
        require_cta=args.require_cta,
        partial=args.partial,
        check_compliance=args.check_compliance,
        required_size=required_size,
    )
    if args.strict:
        errors = errors + warnings
        warnings = []
    result = {
        "ok": not errors,
        "package": str(args.package_dir),
        "kind": args.kind,
        "require_cta": args.require_cta,
        "partial": args.partial,
        "errors": errors,
        "warnings": warnings,
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        if errors:
            print("FAILED")
            for error in errors:
                print(f"- {error}")
        else:
            print(f"OK: {args.package_dir} ({args.kind})")
        for warning in warnings:
            print(f"WARN {warning}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
