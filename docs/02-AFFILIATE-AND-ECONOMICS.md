# 2. Affiliate Program Comparison & Unit Economics Model

**Date:** December 27, 2026

---

## A. Official Affiliate Program Comparison

*Note: All terms below reflect publicly documented program terms as of late 2026 and must be verified inside the partner contract prior to signing.*

| Program | Eligibility | Commission Rate | Attribution / Cookie Window | Allowed Traffic | Reversals & Validation | Payment Timing & Threshold |
|---|---|---|---|---|---|---|
| **Expedia Group Travel Creator Program** (`creator.expediagroup.com`) | Website/content creators; subject to review | **4% on Hotels** (2% on Vacation Rentals) | **30-day cookie** (documented on Expedia/Hotels.com program terms) | Content/SEO permitted; brand-bidding PPC restricted | Cancelled/no-show bookings reversed; validated post-stay | Monthly payout after stay completion (confirm exact threshold in portal) |
| **Booking.com Affiliate Partner Program** (direct / CJ / Awin) | Content sites & travel publishers; approval required | **Up to ~4% of stay value** (or tiered % of Booking's commission) | **Short** — session-based on direct/some networks (24h–30d depending on CJ/Awin offer) | Content/SEO permitted; strict brand-bidding & trademark rules | Reversed on cancellation or no-show; validated **only after guest completes stay** | Monthly after stay completion; minimum payout depends on network/method (e.g., CJ/bank) |
| **Travelpayouts** (`travelpayouts.com`) | Open signup; individual offer approvals | Varies by brand (aggregates Booking, Expedia, Agoda, etc.) | Varies by advertiser (session to 30 days) | Content/SEO; per-offer PPC rules | Confirmed **only after stay completion** | Monthly around mid-month; **$50 USD minimum threshold** (carries over if unmet) |
| **Stay22** (`stay22.com`) | Travel bloggers/publishers; light review | Revenue share (~30% of Stay22's commission; creators report ~$10 avg/booking in public case studies) | Per underlying OTA (via smart link/map) | Content/SEO | Validated **7 days after check-out** | Manual payout request; min **30 days** between requests; **$100 USD** PayPal/transfer ($500 wire) |

### Disclosure Requirements (FTC 16 CFR Part 255)
- Clear, conspicuous disclosure **near the top of each guide** AND **immediately adjacent to outbound affiliate links** (e.g., *"Affiliate link: We may earn a commission if you book, at no extra cost to you."*).
- Outbound affiliate links must include `rel="sponsored nofollow noopener noreferrer"`.

---

## B. Unit Economics Model (No "$25/Booking" Assumption)

Instead of assuming a flat \$25 commission, we model:

$$\text{Net Profit} = (\text{Visits} \times \text{Outbound CTR} \times \text{Booking Conv.} \times \text{Completion Rate} \times \text{Commission per Booking}) - \text{Monthly Costs}$$

Where:
$$\text{Commission per Booking} = \text{Avg. Nightly Rate} \times \text{Avg. Nights} \times \text{Commission Rate}$$

### Baseline Inputs (Illustrative Scenarios — Estimates, Not Guarantees)
- **Monthly Fixed Costs (Pilot):** \$15/month (domain amortized ~$1.25/mo + minimal static hosting/Cloudflare/Vercel free-to-low tier + email/analytics tooling ~$13.75/mo).
- **Average Booking Value (Medical Stay Estimate):**
  - Low: 2 nights × \$140/nt = **\$280** → at 4% = **\$11.20** commission
  - Base: 3 nights × \$165/nt = **\$495** → at 4% = **\$19.80** commission
  - High: 4 nights × \$185/nt = **\$740** → at 4% = **\$29.60** commission

| Metric | Low Case | Base Case | High Case |
|---|---|---|---|
| **Monthly Organic Visits (3 guides)** | 500 | 1,500 | 4,000 |
| **Outbound CTR** | 12% | 18% | 24% |
| **Outbound Clicks** | 60 | 270 | 960 |
| **OTA Booking Conversion** | 2.5% | 4.0% | 5.5% |
| **Gross Bookings** | 1.50 | 10.80 | 52.80 |
| **Stay Completion Rate (1 - Cancel Rate)** | 80% | 85% | 90% |
| **Completed Bookings** | **1.20** | **9.18** | **47.52** |
| **Commission / Completed Booking (4%)** | \$11.20 | \$19.80 | \$29.60 |
| **Gross Monthly Commission** | **\$13.44** | **\$181.76** | **\$1,406.59** |
| **Monthly Operating Costs** | \$15.00 | \$15.00 | \$15.00 |
| **Net Monthly Profit** | **-\$1.56** | **+\$166.76** | **+\$1,391.59** |

### Break-Even Analysis
- **At Base Economics (\$19.80/completed booking, 18% CTR × 4% conv × 85% completion = 0.612% net visit-to-completed-booking):**
  - Commission per visit = `0.00612 × $19.80 = $0.121` (~12.1¢ per visit).
  - To cover **\$15/mo** fixed costs: **~124 organic visits/month** (1 completed booking).
  - If you add **$100/mo** in content/tool/domain costs: **~950 organic visits/month** (~6 completed bookings).
  - **Key takeaway:** Paid ads (Google Ads on hotel terms) rarely work at 4% affiliate commission because CPCs on `"hotels near Mayo Clinic"` typically exceed \$0.12/click; **organic SEO is mandatory** for positive unit economics.
