# Deal Scout state (update after every deploy)

- **Last sweep:** Dec 9 2026 (window Nov 9 – Dec 9 2026). Next window starts Dec 10 2026.
- **Built:** v1.15 — 402 active rows (counts ~479 / 71 / 143). File: `ops/pending/deals_v1.15.json`.
- **Live (as of Dec 11 2026):** v1.14 — 375 rows. **v1.15 not yet deployed** — first task: with
  Shannon's OK, copy `ops/pending/deals_v1.15.json` over root `deals.json`, commit, push, verify 402.
- **Holds awaiting Scott:** see `ops/RULINGS.md` "Open questions".
- **Date flags not yet changed:** Albireo → Powers (Albireo news Oct 20 vs master Aug 20 2026);
  PASCO (Albireo Sep 25 vs master Jul 7); Premier Electric/Kelso (MergerLinks slug 2025-03-27 vs 2025-04).
- **Known gaps:** Crete United added 8 partners in 2025 (only CAM in master; site unreadable);
  Service Logic "newest members" Climate Systems, Clima-Tech, Mock Plumbing undated; ~28 Kelso
  companies undated; Hiller → Wind Point close and Olympus → Network Connex close unconfirmed;
  Veritas → Saber close (expected Q4 2026).
- **Leftover root files to clean up (ask once):** deals_1.json, deals_2.json, deals_3.json,
  "deals (1).json", "index (1).html", index_1.html. The old root `MEP_PE_Deal_Scout_Commercial_PROOF.pdf`
  is internal and now blocked by staticwebapp.config.json.
- Full prior history (sweep logs Sep–Dec 2026, backlog verification) is in the Claude project
  "The Deal Scout"; ask Shannon if you need a specific past decision not covered here.
