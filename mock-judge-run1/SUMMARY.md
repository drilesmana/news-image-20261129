# Mock judge run 1 — SUMMARY (29 Nov ~15:00 WIB, on entry v1, commit 485ec7a)

## Outcome: VERDICT — FIX FIRST, 0/5 duels won (0/6 calls decided)

- Model: KiosAPI `glm-5.3-flash-free` (upstream `z-ai/glm-5.3-flash`, the real
  judge model — self-ID verified 27 Nov). Direct pairwise duels, both orders,
  verbatim judge criteria, 320px PNGs, prompt `duel-prompt.txt`.
- Calls: 10 planned, 6 decided, 1 no-verdict, 3 failed (HTTP 524, two attempts
  each for duels 4a/4b, one for 5a; 5b retry still pending at write time).
  Tokens decided: 18,069. No 402/429/403.
- **Duels: OURS 0, THEIRS 3 — margins 3–4 throughout** (duel 4 vs rank4
  "Spain Votes" and duel 5 vs rank5 "50 stories" undecided — 524s).
- **Overall: FIX FIRST, do NOT submit v1 as-is.** The loss is systematic,
  not marginal: every decided call turns on criterion 3 (reads at ~300px),
  and the mechanism is verified by direct viewing at 300px (see below).

## Method
- Duel script `duel.py` (new): posts TWO images + judge prompt in one call,
  answer format REASON / VERDICT A|B / MARGIN 1–5. 10 calls = 5 duels x 2
  orders, sequential, ~40–90s each. 320px PNGs (ours 109KB; rivals 90–161KB).
- Ground truth: all 5 rivals viewed full-res + ours viewed at 1024 and at
  300px (`ours-300.png`, `rank1-300.png`, `rank5-300.png`).

## Call log (decided)
| Call | Order | Result | Margin | Tokens |
|---|---|---|---|---|
| duel1a | ours A / rank1 B | B (rank1) | 4 | 2,062 |
| duel1b | rank1 A / ours B | A (rank1) | 3 | 3,579 |
| duel2a | ours A / rank2 B | NO VERDICT (content None) | — | 1,397 |
| duel2b | rank2 A / ours B | A (rank2) | 3 | 4,070 |
| duel3a | ours A / rank3 B | B (rank3) | 3 | 3,610 |
| duel3b | rank3 A / ours B | A (rank3) | 4 | 3,351 |
| duel4a/b | vs rank4 "Spain Votes" | FAILED HTTP 524 x2 attempts | — | — |
| duel5a | ours A / rank5 B | FAILED HTTP 524 x2 attempts | — | — |
| duel5b | rank5 A / ours B | retry pending at write time | — | — |

## Per-duel reasons (GLM's own words, condensed)
- **vs rank1 (hendi, 7 stories, huge type): THEIRS 2–0, margins 4+3.**
  "Entry B's seven stories each read clearly from icons and short labels,
  while Entry A's dozens of micro-headlines are illegible at target size and
  partly garbled." Swapped order: "only its few top headlines are readable
  while most items and stat boxes (e.g. 'Mk.7', 'MS.8') collapse into
  illegible, cryptic clutter" — the 'Mk.7'/'MS.8' reads are 320px misreads
  of our true 'M6.7'/'M5.0', but the illegibility itself is real.
- **vs rank2 (10 stories, huge type): THEIRS (1 win + 1 no-verdict), margin 3.**
  "Entry A reads clearly — legible date, five distinct stories... with
  headlines and pictures — while Entry B is a dense mosaic whose dozens of
  stories are far too small to read at 300px, with only a numbers strip
  legible; Entry B's breadth (criterion 2) doesn't outweigh this." Note:
  GLM's "five distinct stories (Taiwan election, Sudan strikes, Ukraine
  power hits, school strike, China succession)" hallucinates a Sudan story
  rank2 does not have — low-res misread; verdict direction consistent.
- **vs rank3 (12 stories, watercolour scenes): THEIRS 2–0, margins 3+4.**
  (Reasons in duel3a/3b JSONs; same criterion-3 pattern.)

## Ground truth — the 300px test (decisive, seen with my own eyes)
- **Ours at 300px (`ours-300.png`): total mush.** Masthead + lead headlines
  faintly readable; stat-strip numbers readable; the entire 24-card grid is
  unreadable grey lines — not one grid story can be read. A viewer at 300px
  can tell it is a 38-story newspaper about Spain/Taiwan/Myanmar, and
  nothing else. Criterion 3 fails hard, and criterion 5 ("legible at about
  300 pixels") fails with it.
- **Rank1 at 300px (`rank1-300.png`): every headline fully readable.**
  SPAIN VOTES / TAIWAN VOTES / 10 KILLED AT AFGHAN SCHOOL / ISRAEL UNITY
  TALK / US STOPS SHIP AT IRAN BLOCKADE / QUAKE 5.0 SHAKES CALIFORNIA /
  CHESS 2-2, date huge. This is what criteria 3+5 demand.
- **Ours at 1024px is fine** (verified in the v1 report): all 38 headlines
  complete, no overflow, DATE CHECK + stat strip + timeline + map present.
  The defect is purely size-dependent — which is exactly what criterion 5
  tests.

## Ground truth — rivals (full-res)
- **Rank1 hendi (7 stories):** 7 huge-type stories, date enormous. Narrowest
  breadth on the board, best legibility. Wins on criteria 3+5 alone.
- **Rank2 quick-heron (10 stories):** lead headline muddled ("Taipei stays
  blue as the DPP doubles its map" vs body: KMT held Taipei 53.8%); Myanmar
  school strike (26 Nov!) as a main card — loose date discipline. Very
  legible. Our date discipline is strictly stronger; it did not matter
  against criterion 3.
- **Rank3 tidy-meteor (12 stories):** watercolour AI scenes, beautiful, very
  legible; includes Cloud One breach (27 Nov). Breadth 12.
- **Rank4 semigajepe ("Spain Votes", ~9 stories):** single-topic Spain page.
  Undecided (524s). Likely loses to us on criterion 2 (breadth) but the
  criterion-3 punishment would still apply.
- **Rank5 golden-gecko (50 stories):** 5 big cards + 45 numbered briefs.
  Legible list format, honest footer framing — but several items dubious:
  Cloud One claimed "first reported Sunday" (reported Fri 27 Nov), Bitcoin
  ~$59,800 price, "Sudan drones kill 19 in Blue Nile", "Iran used Starlink
  vs US forces" — plausible-but-unverified filler. Undecided (524s).

## GLM calibration (this run — direct duels, not Luna)
- GLM's date + breadth reads were CORRECT every time (both name 29 Nov 2026;
  ours broader on criterion 2). Unlike Luna, no hallucinated dates.
- GLM DOES misread small text at 320px ("Mk.7"/"MS.8" for M6.7/M5.0;
  invented "Sudan strikes" in rank2) and calls small-but-clean text
  "garbled". Its "garbled" claims are low-res artefacts — but its verdicts
  rest on real illegibility, verified at 300px by direct viewing.
- The 524 failures cluster after the first ~6 successful calls (free-tier
  down window, same flapping pattern as FreeModel runs 1–4). Retries with
  20–60s gaps did not recover it within ~30 min.

## Overall verdict: FIX FIRST — rebuild v2 legible, do NOT submit v1
- v1's 38-story newspaper is the right shape for a field of dense rivals
  (26 Nov: v5 won 2/5 mock duels that way) but the WRONG shape for this
  board: the live top-5 are sparse and legible (7–12 stories, huge type),
  and the real judge (GLM) + criterion 5 punish density at 300px with
  margins 3–4, consistently across both orders.
- **v2 target: ~12–14 stories, every headline readable at 300px.**
  Shape: masthead + 2–3 big leads (headline ~30pt, summary ~15pt) + 6
  medium cards (headline ~22pt, summary ~14pt) + 4–5 briefs (~14pt) +
  keep stat strip (numbers already read at 300px) + short DATE CHECK.
  That beats rank1 (7), rank2 (10), rank3 (12) on breadth while matching
  them on legibility, and beats rank5's 45 tiny briefs on reads (its 5 big
  cards aside) while beating it on faithfulness (no invented prices/dates).
- Keep all v1 facts (same verified 38-story research pool; pick the 12–14
  most consequential). Keep DATE CHECK + stat strip + timeline (text ≥14pt
  only). Reuse the renderer engine, new layout in `render_v2.py`.
- After v2: fresh mock-judge round on v2 (standing rule) before any submit.
  Deadline 1 Dec 07:00 WIB — ~40h left, a rebuild fits comfortably.

## Files
- `duel.py`, `duel-prompt.txt`, `ours-{256,320,512}.png`,
  `rank{1..5}-{256,320,512}.png`, `ours-300.png`, `rank1-300.png`,
  `rank5-300.png`
- `duel1-oursA-rank1B.json`, `duel1-rank1A-oursB.json`,
  `duel2-oursA-rank2B.json` (content None), `duel2-rank2A-oursB.json`,
  `duel3-oursA-rank3B.json`, `duel3-rank3A-oursB.json`
- `run-duels.sh`, `run-duels.log`, `retry-duels.sh`, `retry-duels.log`,
  per-call logs `duel*.log`
- No repo or entry files were modified by this run.
