# 4. Launch Plan, Approval Gates & 90-Day Review Criteria

**Date:** December 27, 2026

---

## A. Concrete Launch Plan (Pending User Approval)

| Component | Recommendation | Status |
|---|---|---|
| **Hosting Destination** | **Cloudflare Pages** or **Vercel** (static HTML/CSS/JS; \$0/mo starter tier, global CDN, automatic HTTPS) | Proposed — requires user account/approval |
| **Domain** | Short, descriptive `.com` (e.g., `carestayguides.com` or similar; ~\$12–\$15/yr) | Proposed — requires user purchase |
| **Primary Affiliate Partner** | **Expedia Group Travel Creator Program** (4% hotel, 30-day cookie) | Proposed — user must apply & enter tax/payout info |
| **Backup Partner** | **Travelpayouts** (\$50 payout threshold) or **Booking.com** (via CJ/Awin) | Proposed — user must apply |
| **Disclosures** | Top-of-page + link-adjacent FTC disclosures + `rel="sponsored nofollow noopener noreferrer"` | Implemented in local site |
| **Measurement** | Privacy-friendly analytics (e.g., Cloudflare Web Analytics) + Google Search Console + UTM/SubID tracking on `/go/<slug>` | Proposed — configure post-deploy |
| **Rollback Plan** | Static site in Git; instant rollback to prior commit or unpublish DNS/Cloudflare Pages deployment in < 2 minutes | Ready |

---

## B. Explicit User Approval Gates (Blocked Until Approved)

I will **not** perform any of the following without your explicit approval:
1. Applying to Expedia, Booking.com, Travelpayouts, or Stay22.
2. Entering or transmitting any identity, tax (W-9/W-8), or bank/payout details.
3. Purchasing a domain or spending any money.
4. Publishing the site to a live public URL or creating cloud/API credentials.
5. Changing account permissions or sending outreach emails/messages.

---

## C. Post-Launch Weekly Reporting Template (Once Live)

Track separately every week:
- **Search Impressions & Clicks** (Google Search Console — source, date range, top queries)
- **Site Visits** (Analytics — organic vs. direct, sample size `n`)
- **Outbound Clicks & Outbound CTR** (`/go/` clicks ÷ visits)
- **Gross Bookings, Cancellations & Stay Completion Rate** (Affiliate dashboard)
- **Validated / Paid Commissions vs. Costs** (Net profit)
- **Known Data Gaps** (e.g., 30-day attribution lag, unvalidated future check-outs)

---

## D. 90-Day Review Criteria (Evidence-Driven Expansion)

At Day 90 post-launch:
- **Expand (add 3–5 more medical-center guides, e.g., Johns Hopkins, Mass General, Stanford):** Only if organic impressions are growing month-over-month, at least 1 guide reaches page 1–2 for long-tail queries, outbound CTR ≥ 12%, and technical/compliance checks remain clean.
- **Iterate (keep 3 guides, refine copy/tables/UX):** If impressions exist (≥ 500/mo) but CTR or outbound clicks lag (< 10% CTR).
- **Pause / Pivot:** If zero indexing/impressions after technical verification or affiliate partner rejects/terminates account.
