#!/usr/bin/env python3
"""Minimal self-test for validate_article_package.

Run with:  python3 test_validate_article_package.py
Covers the CTA / image / partial-delivery fixes plus core regressions.
No third-party dependencies.
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import validate_article_package as vap  # noqa: E402


PNG_BYTES = b"\x89PNG\r\n\x1a\n"  # 8-byte stub: exists + .png, size unreadable


def real_png(w: int, h: int) -> bytes:
    import struct
    import zlib

    def chunk(typ: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + typ + data + struct.pack(
            ">I", zlib.crc32(typ + data) & 0xFFFFFFFF
        )

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    raw = (b"\x00" + bytes((200, 200, 200)) * w) * h
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(raw, 6))
        + chunk(b"IEND", b"")
    )


def write_cover(pkg: Path, slug: str = "demo", size=None) -> None:
    assets = pkg / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    data = real_png(*size) if size else PNG_BYTES
    (assets / f"{slug}-cover.png").write_bytes(data)


def write_structure(pkg: Path, slug: str = "demo") -> None:
    (pkg / "assets").mkdir(parents=True, exist_ok=True)
    (pkg / "assets" / f"{slug}-structure.png").write_bytes(PNG_BYTES)


def html_doc(*, cover=True, structure=False, cta=False, extra="") -> str:
    imgs = ""
    if cover:
        imgs += '<img src="assets/demo-cover.png" alt="cover">'
    if structure:
        imgs += '<img src="assets/demo-structure.png" alt="structure">'
    cta_line = "<p>扫码体验产品</p>" if cta else ""
    return (
        "<!-- style: test -->"
        '<table role="presentation"><tbody><tr><td>'
        f"<p>正文段落</p>{imgs}{cta_line}{extra}"
        "</td></tr></tbody></table>"
    )


def md_doc(*, cta=False, sources=False, image=True) -> str:
    parts = ["# 标题", "", "正文段落。"]
    if image:
        parts.append("![封面](assets/demo-cover.png)")
    if cta:
        parts.append("扫码体验产品")
    if sources:
        parts.append("来源：https://example.com")
    return "\n".join(parts) + "\n"


def make_pkg(tmp: str, *, html=None, md=None, cover=True, structure=False, slug="demo", cover_size=None) -> Path:
    pkg = Path(tmp)
    if cover:
        write_cover(pkg, slug, size=cover_size)
    if structure:
        write_structure(pkg, slug)
    if html is not None:
        (pkg / f"{slug}.html").write_text(html, encoding="utf-8")
    if md is not None:
        (pkg / f"{slug}.md").write_text(md, encoding="utf-8")
    return pkg


class ValidatorTests(unittest.TestCase):
    def run_full(self, **make_kwargs):
        """Return (errors, warnings)."""
        validate_kwargs = {
            k: make_kwargs.pop(k)
            for k in ("kind", "require_cta", "partial", "check_compliance", "required_size")
            if k in make_kwargs
        }
        kind = validate_kwargs.pop("kind", "generic")
        with tempfile.TemporaryDirectory() as tmp:
            pkg = make_pkg(tmp, **make_kwargs)
            return vap.validate_package(pkg, kind, **validate_kwargs)

    def run_pkg(self, **make_kwargs):
        errors, _ = self.run_full(**make_kwargs)
        return errors

    # Fix 1: CTA is decoupled from the product family.
    def test_product_without_cta_passes(self):
        errors = self.run_pkg(kind="product", html=html_doc(), md=md_doc())
        self.assertEqual(errors, [], errors)

    def test_require_cta_flag_enforces_cta(self):
        errors = self.run_pkg(kind="product", require_cta=True, html=html_doc(), md=md_doc())
        self.assertTrue(any("CTA wording required" in e for e in errors), errors)

    def test_require_cta_satisfied_when_present(self):
        errors = self.run_pkg(
            kind="product",
            require_cta=True,
            html=html_doc(cta=True),
            md=md_doc(cta=True),
        )
        self.assertEqual(errors, [], errors)

    # Fix 2: structure image no longer forced for generic/product; cover still is.
    def test_generic_cover_only_passes(self):
        errors = self.run_pkg(kind="generic", html=html_doc(), md=md_doc())
        self.assertEqual(errors, [], errors)

    def test_ai_news_requires_structure(self):
        errors = self.run_pkg(
            kind="ai-news",
            html=html_doc(structure=False),
            md=md_doc(sources=True),
        )
        self.assertTrue(any("structure image" in e for e in errors), errors)

    def test_ai_news_with_structure_passes(self):
        errors = self.run_pkg(
            kind="ai-news",
            structure=True,
            html=html_doc(structure=True),
            md=md_doc(sources=True),
        )
        self.assertEqual(errors, [], errors)

    def test_missing_cover_fails(self):
        errors = self.run_pkg(html=html_doc(cover=True), md=md_doc(), cover=False)
        # cover file not written, but html references it -> missing asset error.
        self.assertTrue(any("missing image asset" in e for e in errors), errors)

    # Fix 3: partial deliverables allow md-only / html-only.
    def test_partial_md_only_passes(self):
        errors = self.run_pkg(partial=True, md=md_doc(), html=None)
        self.assertEqual(errors, [], errors)

    def test_partial_html_only_passes(self):
        errors = self.run_pkg(partial=True, html=html_doc(), md=None)
        self.assertEqual(errors, [], errors)

    def test_non_partial_md_only_fails(self):
        errors = self.run_pkg(md=md_doc(), html=None)
        self.assertTrue(any("no HTML files found" in e for e in errors), errors)

    def test_partial_relaxes_cover_requirement(self):
        errors = self.run_pkg(partial=True, html=html_doc(cover=False), md=None, cover=False)
        self.assertEqual(errors, [], errors)

    # Regressions: structural checks still fire.
    def test_section_shell_rejected(self):
        errors = self.run_pkg(html=html_doc(extra="<section>x</section>"), md=md_doc())
        self.assertTrue(any("section/article" in e for e in errors), errors)

    def test_core_judgment_leak_rejected(self):
        errors = self.run_pkg(html=html_doc(), md=md_doc() + "\n核心判断：xxx\n")
        self.assertTrue(any("core-judgment" in e for e in errors), errors)

    def test_two_h1_rejected(self):
        bad_md = "# 一\n\n# 二\n\n![封面](assets/demo-cover.png)\n"
        errors = self.run_pkg(html=html_doc(), md=bad_md)
        self.assertTrue(any("exactly one Markdown H1" in e for e in errors), errors)

    # Compliance: ad-law superlatives and WeChat inducement surface as warnings,
    # not failures, and ordinary "最难/最小" wording must not trip them.
    def test_clean_copy_has_no_warnings(self):
        errors, warnings = self.run_full(html=html_doc(extra="<p>先转最难的一张</p>"), md=md_doc())
        self.assertEqual(errors, [], errors)
        self.assertEqual(warnings, [], warnings)

    def test_superlative_warns_not_fails(self):
        errors, warnings = self.run_full(html=html_doc(extra="<p>全网最便宜</p>"), md=md_doc())
        self.assertEqual(errors, [], errors)
        self.assertTrue(any("极限词" in w and "最便宜" in w for w in warnings), warnings)

    def test_inducement_warns(self):
        errors, warnings = self.run_full(html=html_doc(extra="<p>转发到朋友圈领取</p>"), md=md_doc())
        self.assertTrue(any("诱导" in w for w in warnings), warnings)

    def test_no_compliance_flag_suppresses_warnings(self):
        _, warnings = self.run_full(
            html=html_doc(extra="<p>全网最便宜</p>"), md=md_doc(), check_compliance=False
        )
        self.assertEqual(warnings, [], warnings)

    # HTML-side core-judgment leak (previously only Markdown was checked).
    def test_html_core_judgment_leak_rejected(self):
        errors = self.run_pkg(html=html_doc(extra="<p>核心判断：xxx</p>"), md=md_doc())
        self.assertTrue(any("core-judgment" in e for e in errors), errors)

    # Cover/structure image dimension checks (16:9 warn + --image-size exact).
    def test_cover_wrong_aspect_warns(self):
        errors, warnings = self.run_full(html=html_doc(), md=md_doc(), cover_size=(800, 600))
        self.assertEqual(errors, [], errors)
        self.assertTrue(any("not 16:9" in w for w in warnings), warnings)

    def test_cover_16_9_no_size_warning(self):
        errors, warnings = self.run_full(html=html_doc(), md=md_doc(), cover_size=(1280, 720))
        self.assertEqual(errors, [], errors)
        self.assertFalse(any("16:9" in w for w in warnings), warnings)

    def test_required_size_mismatch_errors(self):
        errors, _ = self.run_full(
            html=html_doc(), md=md_doc(), cover_size=(1280, 720), required_size=(1200, 675)
        )
        self.assertTrue(any("expected 1200x675" in e for e in errors), errors)

    def test_required_size_match_passes(self):
        errors, warnings = self.run_full(
            html=html_doc(), md=md_doc(), cover_size=(1200, 675), required_size=(1200, 675)
        )
        self.assertEqual(errors, [], errors)
        self.assertEqual(warnings, [], warnings)


if __name__ == "__main__":
    unittest.main(verbosity=2)
