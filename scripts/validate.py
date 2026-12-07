#!/usr/bin/env python3
"""Zero-dependency static consistency validator for blue-white-design."""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

CORE_FILES = [
    "DESIGN.md",
    "SKILL.md",
    "references/design-spec.md",
    "references/deep-blue-white.md",
    "references/light-blue-white.md",
    "references/pptx-guide.md",
    "assets/blue-white-report-template.html",
    "assets/blue-white-light-report-template.html",
]

TEMPLATES = {
    "assets/blue-white-report-template.html": "deep",
    "assets/blue-white-light-report-template.html": "light",
}

FORBIDDEN_PATH_PATTERNS = [
    re.compile(r"/Users/[A-Za-z0-9._-]+/"),
    re.compile(r"/home/[A-Za-z0-9._-]+/"),
    re.compile(r"[A-Za-z]:\\\\Users\\\\"),
]


def main() -> int:
    errors: list[str] = []

    # 1. Core files existence
    for rel in CORE_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing core file: {rel}")
    if errors:
        return report(errors)

    # 2. Extract canonical version from DESIGN.md
    design_md = (ROOT / "DESIGN.md").read_text(encoding="utf-8")
    ver_match = re.search(r"#\s+Blue-White Design System\s+\((v\d+\.\d+)\)", design_md)
    if not ver_match:
        errors.append("DESIGN.md missing canonical version header '(vX.Y)'")
        canonical_ver = None
    else:
        canonical_ver = ver_match.group(1)

    if canonical_ver:
        for rel in CORE_FILES + ["README.md", "CHANGELOG.md"]:
            txt = (ROOT / rel).read_text(encoding="utf-8")
            if canonical_ver not in txt:
                errors.append(f"{rel} does not mention canonical version {canonical_ver}")

    # 3. Validate @path references in DESIGN.md
    at_refs = sorted(set(re.findall(r"@([a-zA-Z0-9_./-]+\.(?:md|html|png|json))", design_md)))
    for ref in at_refs:
        if not (ROOT / ref).is_file():
            errors.append(f"DESIGN.md @path reference does not exist: @{ref}")

    # 4. Validate HTML templates
    for rel, expected_style in TEMPLATES.items():
        txt = (ROOT / rel).read_text(encoding="utf-8")
        if f'data-blue-white-style="{expected_style}"' not in txt:
            errors.append(f'{rel} missing data-blue-white-style="{expected_style}"')

        m = re.search(r"<style[^>]*>(.*?)</style>", txt, re.S)
        if not m:
            errors.append(f"{rel} missing <style> block")
            continue
        css = m.group(1)

        defined = set(re.findall(r"(--[a-zA-Z0-9_-]+)\s*:", css))
        used = set(re.findall(r"var\((--[a-zA-Z0-9_-]+)", css))
        unused = sorted(defined - used)
        undefined = sorted(used - defined)
        if unused:
            errors.append(f"{rel} has unused CSS variables: {unused}")
        if undefined:
            errors.append(f"{rel} has undefined CSS variables: {undefined}")

        css_no_root = re.sub(r":root\s*\{[^}]*\}", "", css, flags=re.S)
        hex_outside = sorted(set(re.findall(r"#[0-9a-fA-F]{3,8}\b", css_no_root)))
        if hex_outside:
            errors.append(f"{rel} has hardcoded hex colors outside :root: {hex_outside}")

        bf = len(re.findall(r"(?<!-webkit-)backdrop-filter\s*:", css))
        wbf = len(re.findall(r"-webkit-backdrop-filter\s*:", css))
        if bf != wbf:
            errors.append(f"{rel} mismatched backdrop-filter ({bf}) vs -webkit-backdrop-filter ({wbf})")

        for required_rule in [
            "@supports",
            "@media print",
            "prefers-reduced-motion",
            "forced-colors:active",
        ]:
            if required_rule not in css.replace(" ", "") and required_rule not in css:
                errors.append(f"{rel} missing required fallback rule: {required_rule}")

        if "--pill:9999px" not in css.replace(" ", ""):
            errors.append(f"{rel} expected --pill:9999px for capsule radius consistency")

    # 5. Check for leaked device absolute paths in core files
    for rel in CORE_FILES:
        txt = (ROOT / rel).read_text(encoding="utf-8")
        for pat in FORBIDDEN_PATH_PATTERNS:
            if pat.search(txt):
                errors.append(f"{rel} contains forbidden absolute device path matching {pat.pattern}")

    return report(errors, canonical_ver)


def report(errors: list[str], version: str | None = None) -> int:
    if errors:
        print(f"FAILED ({len(errors)} issue(s)):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"OK: blue-white-design {version or ''} passed all static consistency checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
