# `.ailog` Affiliate & Vendor Partnership Strategy

**Status:** v0.1 — internal  
**Last updated:** 2026-07-03

## What this is

A list of UK/EU/global vendors we can realistically partner with to fund the `.ailog` open-source project, the benchmark page, and the CS50-style curriculum. Revenue = small affiliate commissions (~3-5%) on hardware sales. Never sponsor-driven ranking. Vendor-neutral recommendations always.

## Selection criteria

A vendor qualifies for `.ailog` partnership if it meets ALL of these:

1. **Sells hardware users actually need for `.ailog`** (GPUs, NPUs, edge devices, repairable laptops)
2. **Has a public affiliate/partner program** with reasonable terms
3. **UK + EU presence** (the user's geographic priority)
4. **Does not require exclusivity** (we never sign "only recommend us" contracts)
5. **Has reliable fulfilment** (no drop-shippers with 6-week shipping)
6. **Respects right-to-repair** (the iFixit criterion)

We apply the iFixit repairability score as a **primary** filter. Vendors selling primarily non-repairable devices get cut.

## Tier 1 — Real affiliate programs (start here)

### Currys (UK)
- **URL:** https://currys.co.uk
- **Program:** Awin affiliate network
- **Commission:** ~3% on tech
- **Coverage:** UK, Ireland. Massive laptop/desktop/parts catalog.
- **Strength:** UK household name, Currys PC World branding covers tech enthusiasts, broad consumer reach.
- **Weakness:** Catalog huge but skewed to consumer gaming laptops, not pro workstations.
- **Action:** Sign up via Awin (https://ui.awin.com). Apply for "Computing" + "Gaming Laptops" categories. Affiliate links via `awin1.com/cread.php?s=XX&t=X&v=XX&clickref=X&p=XX`.

### Box.co.uk
- **URL:** https://box.co.uk
- **Program:** Awin
- **Commission:** ~5% on components
- **Coverage:** UK consumer + gaming
- **Strength:** Strong component catalog (GPUs, CPUs, motherboards), inventory-deep.
- **Weakness:** Smaller reach than Currys.
- **Action:** Same Awin program.

### Scan.co.uk
- **URL:** https://scan.co.uk
- **Program:** Awin
- **Commission:** ~3-5%
- **Coverage:** UK enthusiast / workstation
- **Strength:** The pro system builder of the UK. 3XS workstations are the canonical UK custom-build brand.
- **Weakness:** Niche audience.
- **Action:** Awin + direct partnership email.

### Aria.co.uk
- **URL:** https://aria.co.uk  
- **Program:** Awin
- **Commission:** ~4%
- **Coverage:** UK enthusiast
- **Strength:** Strong component stock; respected reviews.
- **Action:** Awin.

### Amazon UK Associates
- **URL:** https://affiliate-program.amazon.co.uk
- **Commission:** 1-4% (varies by category, lower for electronics)
- **Strength:** Ubiquitous. Every Pi, every NUC, every consumer GPU exists here.
- **Weakness:** Low rates; ethical concerns about Amazon's labour / market practices.
- **Action:** Open Associates account with disclosure policy. Use ONLY for items not available at UK retailers above. Mark with `rel="sponsored nofollow"` + visible "aff" badge.

## Tier 2 — Specialist / repairable

### Framework
- **URL:** https://frame.work
- **Program:** Direct (no marketplace) — affiliate via Partnerstack
- **Commission:** ~3%
- **Coverage:** Global
- **Strength:** THE right-to-repair laptop. 10/10 iFixit. Our #1 repairability pick.
- **Action:** Apply via Partnerstack. Already accepted by right-to-repair ecosystem.

### System76
- **URL:** https://system76.com
- **Program:** Direct partnership
- **Commission:** ~5%
- **Coverage:** Global (ship from US)
- **Strength:** Open firmware, Linux-first. Aligns with `.ailog` open-source ethos.
- **Action:** Email sales@system76.com asking about affiliate program.

### iFixit (cross-promotion, not affiliate)
- **URL:** https://www.ifixit.com
- **Program:** None needed — cross-promote their repair guides next to hardware picks
- **Why include:** iFixit's repairability scores drive the credibility of our repairability-first recommendations.

## Tier 3 — Edge / Pi / niche

### The Pi Hut
- **URL:** https://thepihut.com
- **Program:** Direct affiliate
- **Commission:** ~5%
- **Coverage:** UK + global shipping
- **Strength:** THE Pi retailer for the UK. Our edge-tier recommendations default to here.
- **Action:** Email affiliates@thepihut.com.

### Pimoroni
- **URL:** https://shop.pimoroni.com
- **Program:** Direct affiliate via Awin
- **Commission:** ~5%
- **Coverage:** Global
- **Strength:** Pi accessories, AI HAT+, RP2040, sensors.
- **Action:** Awin.

### CPC Farnell / element14
- **URL:** https://uk.farnell.com
- **Program:** Direct affiliate
- **Commission:** 2-3%
- **Coverage:** Global trade + hobbyist
- **Strength:** NUCs, industrial Pi, embedded AI.
- **Action:** Email affs@farnell.com.

## Tier 4 — Cloud compute (training fallbacks)

### Google Colab
- **Program:** No affiliate (Google doesn't do affiliate for Colab)
- **Action:** Just link; recommend as the "no-GPU floor" in the benchmark page.

### Lambda Labs
- **URL:** https://lambdalabs.com
- **Program:** Direct affiliate
- **Commission:** $25 credit per signup (referral-based)
- **Strength:** Cloud RTX 4090 / H100 instances. Industry-standard.
- **Action:** Email partners@lambda.ai.

### RunPod
- **URL:** https://runpod.io
- **Program:** Direct affiliate via impact.com
- **Commission:** 10% revenue share
- **Action:** Apply via impact.com.

### Vast.ai / CoreWeave
- **Lower priority**. Spots for the "GPU-poor user" similar to Colab.

## How the affiliate system actually works on the page

Every vendor link carries:
- `rel="sponsored nofollow"` (legal compliance, search-engine transparency)
- A visible **aff** badge in the UI
- A footer disclosure: *"Links marked 'aff' give us a small commission at no cost to you."*

**Never** promote a product that wouldn't pass our benchmark matrix. If a vendor pays for placement, we refuse. **Open benchmark + repairability gate** = public accountability.

## The hardware-first vocabulary

When recommending, we always frame in terms of:
1. **What this device runs (today)** — link to `/benchmarks/`
2. **What it will run (in 2-5 years)** — road map projection
3. **What it costs over its lifetime** — TCO with depreciation
4. **How long you'll keep it** — repairability + longevity score
5. **What you save vs subscription** — lock-in cost comparison

Example copy template for an entry:

> "The Framework Laptop 13 with AMD Ryzen AI 9 runs `.ailog` adapters at 40 tok/s on its 50-TOPS NPU at 23W battery. At £1,399 today, with iFixit repairability 10/10, you'll keep this for 7+ years — £200/year if it holds 30% value at year 7. Compare to paying Cursor £840 over the same period for nothing you own."

## Targets for the next 90 days

1. **Sign up Awin** — qualifies us for Currys/Box/Scan/Aria (UK 70% coverage) → 2 weeks
2. **Open Amazon UK Associates** — fallback for niche items → 3 days
3. **Direct partnership with Framework** — already aligned, just paperwork → 2 weeks
4. **Direct partnership with The Pi Hut** — small UK outfit, quick to reply → 1 week
5. **Email iFixit about co-branding repairability scores** — could be reciprocal → 1 month

## Expected revenue (conservative year-1 projection)

Assumptions:
- 1,000 first-month benchmark page visitors → 50,000 by month 12
- 3% click-through to vendor links (industry avg)
- 2% conversion to sale
- AOV £800 (computer purchase)
- 4% blended commission

| Month | Visitors | Click-throughs | Sales | Gross revenue | `.ailog` budget |
|---|---|---|---|---|---|
| 1-3 | 5,000 | 150 | 3 | £96 | £96 |
| 4-6 | 20,000 | 600 | 12 | £384 | £480 |
| 7-9 | 50,000 | 1,500 | 30 | £960 | £1,440 |
| 10-12 | 80,000 | 2,400 | 48 | £1,536 | £2,016 |

Year-1 affiliate revenue: **~£4,000**. Enough to fund:
- Domain (ailog.dev, ~£50/yr)
- One Colab Pro subscription for testing (~£50/mo)
- 1 hackathon / meetup at RAEng
- Buffer for legal/IP filings (trademarks ~£500, patents ~£3,000 each — need buffer for 1 patent application)

## What this funds without taking VC money

The `.ailog` project should self-fund via:
- Affiliate commissions from /buy/ (this document)
- GitHub Sponsors (after ~100 stars)
- RAEng Enterprise Fellowship (£75k if granted)
- Optional: Patreon/BuyMeACoffee for individuals who want to support the project
- Optional: paid managed hosting for the enterprise tier (compliance / on-prem)

NO VCs. NO data harvesting. NO telemetry. The moat is the format and the community, not the revenue stream.

## Ethics

1. **Never rank based on commission rate.** If a vendor pays 8% but benchmarks poorly, they get cut.
2. **Always show repairability score.** If a vendor's products are un-repairable, we recommend the alternative.
3. **Disclose aggressively.** Every sponsored link gets `rel="sponsored nofollow"`, every page has the footer disclosure.
4. **Refund properly.** If a product has issues, we link to iFixit teardowns to back up any claim.
5. **Test what we recommend.** All picks must have a real `.ailog` benchmark on `/benchmarks/`.

## Action items for this week

- [ ] Sign up Awin (UK affiliate network)
- [ ] Open Amazon UK Associates
- [ ] Email Framework about Partnerstack
- [ ] Email The Pi Hut about affiliate program
- [ ] Publish `/buy/` page with first 7 picks
- [ ] Add affiliate disclosure footer to benchmark page
- [ ] Write 1 blog post: "What the right AI hardware actually costs in 2026"
