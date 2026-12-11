# Deal Scout — operating instructions for Claude Code

This repo (`Sallen-Runding/mep-roll-up-report`) **is the live site** https://deal-tracker.runding.com/.
Azure Static Web Apps publishes the **repo root** on every push to `main` (≈1–3 min). Every file
in the repo is public unless `staticwebapp.config.json` blocks it — internal material lives only in
`ops/` and this file, both blocked there. Never put internal notes anywhere else.

Deal Scout is Runding's institutional PE deal tracker: commercial-only U.S. (and Canada) MEP and
Fire/Life-Safety/Security **service contractor** transactions. Owner: Shannon Allen. Scott Avirett
(CEO) is the domain reviewer; his rulings are canonical (see `ops/RULINGS.md`).

Read `ops/RULES.md`, `ops/SOURCES.md`, `ops/RULINGS.md` and `ops/STATE.md` before any update.

## Files that matter
| Path | What it is |
|---|---|
| `index.html` | The live page. Loads `deals.json` at runtime, computes KPIs live. **Do not edit unless Shannon asks.** It carries GA4, rs.js and Apollo tracking tags (Jonathan Jenkins, Nov 12 2026) — any edit must start from the current repo copy and keep them. |
| `deals.json` | The data. The page only reads this exact filename at the repo root. |
| `deals_1.json`, `deals_2.json`, `deals_3.json`, `deals (1).json`, `index (1).html`, `index_1.html` | Leftover upload copies; safe to delete (ask Shannon once). |
| `ops/build_scout_pdf.py` | Builds Scott's internal PDF proof: `python3 ops/build_scout_pdf.py deals.json ops/logo.png ops/proofs/<name>.pdf` (needs `pip install reportlab`). |
| `ops/logs/` | One sweep log per update (markdown). |
| `ops/pending/` | Data versions built but not yet deployed. |

## deals.json schema (keep exactly)
Top level: `meta` (title, scope, subsectors, baseline_start, current_through `YYYY-MM`, version,
last_updated `YYYY-MM-DD`, rules, counts), `deals[]`, `top5`, `top10`, `changelog[]`, `intel[]`
(5 blocks `{h, items[]}`: Highest-frequency acquirers / New platform formations / Recapitalizations
/ Public strategic consolidators / Structural indicators), `notes` {new, archive}.

Deal row: `id` (next integer), `sponsor` (house format **"Platform (Sponsor)"**, reuse an existing
label exactly — grep before inventing), `target`, `subsector` (one of the 6), `geography` (City, ST
or blank), `employee_count` (null unless sourced), `deal_type` (Add-on / Platform … / Recap …),
`transaction_date` (`YYYY-MM-DD`, `YYYY-MM` or `YYYY`), `date_precision` (exact/month/year),
`date_basis` (announced/closed/effective/reported/…), `source` (publisher names), `subsector_detail`,
`new_in` (version string), optional `archived`, `archive_reason`, `corrected_in`.

**Recompute `meta.counts` after every change** (the PDF reads them; the page computes its own):
- tracked_line_items = active (non-archived) rows
- implied_transaction_volume = "~N": sum over active rows, counting `"aggregate, N"` deal types as N, else 1
- platform_recap_events = active rows whose deal_type contains platform/buyout/recap
- active_commercial_platforms = distinct `sponsor.split(' (')[0]` over active rows
Also bump `meta.version` (1.15 → 1.16 …), `last_updated`, `current_through`, set `notes.new`, and
append a `changelog` entry describing every add, correction, archive and hold.

## Monthly update procedure ("run the Deal Scout update")
1. **Check live state first**: `curl -s https://deal-tracker.runding.com/deals.json` → note `meta.version`
   and counts; compare with repo `deals.json`. If `ops/pending/` holds an undeployed version, ask
   Shannon whether to ship it first.
2. **Scott/Shannon items**: ask Shannon for any deal links Scott sent (Teams/email/LinkedIn). Never open
   LinkedIn — ask for pasted text or screenshots. Will Schryver posts usually have a matching
   schryverco.com/insights page you can read.
3. **Sweep** every source in `ops/SOURCES.md` for the window since the last sweep (see `ops/STATE.md`),
   using parallel subagents (≈6: Tier 1 + Schryver; Kelso & any platform Scott flags; fire/security
   platforms; HVAC/plumbing/BAS platforms; electrical/utility platforms; wires + advisors + PE press).
   Give each a search cap (~35) so they don't exhaust the shared budget, the master list for dedupe,
   and the rules. Also report 2025–26 deals missing from the master as backlog.
4. **Decide** each candidate per `ops/RULES.md` + `ops/RULINGS.md`: ADD (sourced, dated, in scope),
   HOLD (scope question for Scott), OUT. Never guess a date/city/sponsor — month/year/blank instead.
5. **Build** the new `deals.json`, validate (every subsector one of 6; dates parse; no duplicate
   sponsor+target among active rows; JSON loads), render-check `index.html` locally (headless browser:
   KPI strip and row count equal active rows, no console errors).
6. **Proof**: build the PDF proof into `ops/proofs/` (new rows highlighted) and the sweep log into
   `ops/logs/YYYY-MM-DD.md` (adds, corrections, holds with reasons, out, coverage gaps, blocked sites).
7. **STOP for approval.** Show Shannon a short summary (table of new deals, holds for Scott, counts)
   and wait for an explicit "go" before touching `main`.
8. **Deploy** on approval: commit `deals.json` (and `ops/` updates) to `main` with a clear message
   (e.g. `Deal Scout v1.16: 14 new deals (Dec 10 – Jan 8)`), push, wait ~3 min, then re-fetch
   `https://deal-tracker.runding.com/deals.json?nc=<timestamp>` and confirm `meta.version`/counts.
   Report the live first-box number to Shannon. Update `ops/STATE.md`.
9. Never commit anything to the repo root except `deals.json` (and `index.html` only when asked).

## Hard rules for git
- Never force-push, never rewrite history, never delete `index.html`, `robots.txt`, `CNAME`.
- If `staticwebapp.config.json` is ever changed, re-verify after deploy that `/CLAUDE.md` and
  `/ops/RULES.md` return 404 on the live site.
