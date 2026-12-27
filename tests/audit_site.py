import json
import os
import re
import xml.etree.ElementTree as ET
from pathlib import Path

SITE_DIR = Path("/home/antigravity/hotel-affiliate-pilot/site")
ERRORS = []
PASSES = []

def check(cond, msg):
    if cond:
        PASSES.append(f"PASS: {msg}")
    else:
        ERRORS.append(f"FAIL: {msg}")

html_files = sorted(SITE_DIR.rglob("*.html"))
check(len(html_files) == 6, f"Expected 6 HTML files, found {len(html_files)}")

for path in html_files:
    rel = path.relative_to(SITE_DIR).as_posix()
    text = path.read_text(encoding="utf-8")

    # Basic HTML & SEO tags
    check("<title>" in text and "</title>" in text, f"{rel}: has <title>")
    check('name="viewport"' in text, f"{rel}: has viewport meta")
    check('href="#main-content"' in text, f"{rel}: has skip link")
    check(len(re.findall(r"<h1\b", text)) == 1, f"{rel}: has exactly 1 <h1>")

    if rel == "go/index.html":
        check('content="noindex, nofollow"' in text, f"{rel}: has noindex, nofollow")
    else:
        check('name="description"' in text, f"{rel}: has meta description")
        check('rel="canonical"' in text, f"{rel}: has canonical link")

    # Validate JSON-LD blocks
    ld_blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)
    for idx, block in enumerate(ld_blocks):
        try:
            json.loads(block)
            PASSES.append(f"PASS: {rel}: JSON-LD block #{idx+1} valid JSON")
        except json.JSONDecodeError as e:
            ERRORS.append(f"FAIL: {rel}: JSON-LD block #{idx+1} invalid: {e}")

    # Check internal links & affiliate rel attributes
    for m in re.finditer(r'<a\s+[^>]*href="([^"]+)"[^>]*>', text):
        tag = m.group(0)
        href = m.group(1)
        if href.startswith("#") or href.startswith("javascript:") or href.startswith("http"):
            continue
        target_part = href.split("?")[0].split("#")[0]
        resolved = (path.parent / target_part).resolve()
        check(resolved.exists(), f"{rel}: internal link '{href}' resolves to {resolved.name}")
        if "go/index.html" in href:
            check('rel="sponsored nofollow noopener noreferrer"' in tag, f"{rel}: /go/ link has sponsored+nofollow rel")

    # Check payload size (< 50 KB)
    size_kb = path.stat().st_size / 1024
    check(size_kb < 50, f"{rel}: lightweight HTML payload ({size_kb:.1f} KB < 50 KB)")

# Check robots.txt & sitemap.xml
robots = (SITE_DIR / "robots.txt").read_text(encoding="utf-8")
check("Disallow: /go/" in robots, "robots.txt disallows /go/")

sitemap_text = (SITE_DIR / "sitemap.xml").read_text(encoding="utf-8")
try:
    root = ET.fromstring(sitemap_text)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [el.text for el in root.findall("s:url/s:loc", ns)]
    check(len(locs) == 5, f"sitemap.xml lists 5 indexable URLs (found {len(locs)})")
    for loc in locs:
        rel_path = loc.replace("https://aloksinha506.github.io/carestay-guides/", "") or "index.html"
        check((SITE_DIR / rel_path).exists(), f"sitemap URL maps to existing file: {rel_path}")
except ET.ParseError as e:
    ERRORS.append(f"FAIL: sitemap.xml parse error: {e}")

print(f"Total checks: {len(PASSES) + len(ERRORS)} | Passed: {len(PASSES)} | Failed: {len(ERRORS)}")
for p in PASSES:
    print(p)
for e in ERRORS:
    print(e)
raise SystemExit(1 if ERRORS else 0)
