# Deal Scout standing rules (non-negotiable)

1. **Orion Group is Tier 1 — never skip.** orionservicesgroup.com (homepage + /news) every pass.
   Sponsor label is always **"Orion Group / Alpine Investors"** (Astra Service Partners name retired
   Sep 25 2026; astraservicepartners.com is dead). **Cobalt Service Partners stays distinct** (separate
   Alpine platform). Leo (facilities maintenance) rows use "Orion Group / Alpine Investors (Leo)".
2. **Re-audit tracked platforms** on their own news/acquisition pages every pass, not just aggregators
   (PremiStar and Ambient/ICG were badly undercounted by aggregators).
3. **Table format is fixed** (`index.html`): grid with columns # | Acquirer / Sponsor | Target |
   Subsector | Geography | Deal Type | Transaction Date | Source. Never redesign as cards.
4. **Filter pills fixed**: Subsector, Platform, Deal Type, Geography (in that order). "Platform" not "Sponsor".
5. **Subsector = exactly one of 6**: `Fire, Life, Safety, Security` · `HVAC / Mechanical / Refrigeration`
   · `Plumbing` · `Electrical` · `Building Controls / BAS` · `Energy Services / ESCO`. Fire/security-
   flagged targets route to Fire, Life, Safety, Security. Utility/telecom infra, power testing,
   generators → Electrical. Facilities management → HVAC / Mechanical / Refrigeration. Keep the
   granular description in `subsector_detail`.
6. **Commercial-only.** OUT: residential (and any residential mix — Scott, Nov 12 2026), manufacturers,
   pure distributors (distributors that also self-perform service are IN), manufacturers' reps
   without a contracting arm, SaaS, roofing/restoration, janitorial, process automation, A&E /
   engineering / consulting firms, staffing firms. IN: utility & telecom infrastructure contractors,
   facilities-management platforms (incl. restaurant-serving), Canadian targets.
7. **Blanks over estimates.** Never infer a date, city, sponsor or employee count. Every row needs a
   real source (press release, company site, counsel/advisor release, credible trade press or
   aggregator such as PrivSource/Schryver).
8. **Baseline Jan 1 2025 – present.** Pre-2025 deals go only into Section 04 (`intel`) context.
9. **Never delete a row** — set `archived: true` + `archive_reason` (e.g. pre-baseline, duplicate,
   reclassified).
10. **Public strategic buyers** (APi, Comfort Systems, EMCOR, Legence, Limbach, MYR, Primoris, MasTec,
    Securitas, FirstService/Century Fire, Carrier, ESOA, SOLV…) stay out of the master; note in the
    "Public strategic" intel block.
11. **Live site shows no versioning artifacts** (no DRAFT, version label, changelog, highlights);
    those live only in the PDF proof, which must match the data exactly.
12. **Proactively source** — check platform and sponsor sites directly, not only search results.
13. Never open LinkedIn URLs or bypass robots/paywalls (no curl/archive mirrors around a block).
14. Signed-not-closed deals may be added with deal_type noting it (e.g. "Platform (secondary; signed,
    close not confirmed)"); flag for a closing check on later passes.
