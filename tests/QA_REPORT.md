# Local QA & Verification Report — CareStay Guides

**Date:** December 27, 2026  
**Local Server:** `http://localhost:4173/` (`python3 -m http.server 4173`)

---

## 1. Automated Static Audit (`tests/audit_site.py`)
- **Result:** **PASS** (0 failures across all 6 HTML files, `sitemap.xml`, and `robots.txt`).
- **Checks Verified:**
  - Every page has `<title>`, `<meta name="viewport">`, skip link (`#main-content`), and exactly one `<h1>`.
  - All 5 indexable pages have `<meta name="description">`, `<link rel="canonical">`, and lightweight payloads (4.2 KB – 14.4 KB).
  - All JSON-LD (`WebSite`, `BreadcrumbList`, `Article`, `FAQPage`) blocks parse as valid JSON.
  - All outbound `/go/index.html` links include `rel="sponsored nofollow noopener noreferrer"`.
  - `/go/index.html` includes `<meta name="robots" content="noindex, nofollow">` and `robots.txt` disallows `/go/`.

---

## 2. Live Browser QA (Desktop `1280x712` & Mobile `375x812`)

| Test Case | Outcome | Reproduction Steps & Evidence |
|---|---|---|
| **Desktop Homepage (`/`)** | **PASS** (after fix) | Loaded HTTP 200; verified amber FTC disclosure banner and 3 guide cards. **Initial failure:** `favicon.ico` 404 in browser console. **Fix applied:** Added inline SVG `<link rel="icon">` to all 6 HTML files. |
| **Table Filter Controls (`/guides/mayo-clinic-rochester.html`)** | **PASS** | Clicked `Full Kitchen` -> `aria-pressed="true"`, status updated to `Showing 1 of 4 properties.`, only *Residence Inn* visible. Clicked `All (4)` -> reset to `Showing 4 of 4 properties.`. |
| **Affiliate Placeholder (`/go/index.html`)** | **PASS** | Clicked `Check Availability (Placeholder)` under *The Kahler Grand Hotel* -> loaded `/go/index.html?hotel=kahler-grand-rochester&phone=507-280-6200` showing `PARTNER_ID_PENDING` and verified front-desk phone without faking availability. |
| **Mobile Layout & Menu (`375x812`, `/guides/md-anderson-houston.html`)** | **PASS** | `Menu` button toggled `aria-expanded` (`false` <-> `true`) and nav link visibility. All page containers remained `360px` wide with zero page-level horizontal overflow; comparison table stayed contained inside its scrollable wrapper. |
| **Remaining Routes (`/guides/cleveland-clinic-main-campus.html`, `/methodology.html`)** | **PASS** | Both returned HTTP 200 with expected headings and structure. |

- **Latest Browser Evidence Screenshot:** `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/d37a5d30-8028-430a-a066-b5c672548d18/browser_evidence/d3a812ac9691c37853b09af86356ac75/final_step_16.png`
- **Note:** No simulated bookings were treated as real, and no search indexing or ranking claims are made for this local-only pilot.
