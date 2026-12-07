# Weekly refresh · December 7, 2026

- NBA results now cover 336 completed games / 491 players through December 6, America/New_York. Three bounded batches covered November 22–28, November 29–December 5, and December 6, including correction overlap. All 48 scoreboard dates from opening night are present; player points reconcile to every official final game score.
- Resolved the November 25 blocker with the [NBA official final scorer report](https://statsdmz.nba.com/pdfs/20261125/20261125_SACGSW.pdf). Its 21 participating players and counting lines reconcile to ESPN; Nique Clifford is absent from the official table. A reviewed manifest excludes only ESPN's exact contradictory placeholder for game 401909324 / athlete 4702384. Changed row content, participant pool, game or final scores fail again. No DNP reason is inferred; raw ESPN evidence is retained. The complete report was reviewed through the web PDF text reader; direct download failed twice, so no PDF-file checksum is claimed. Public game provenance links the correction and source.
- League `noz9r7uxmphcb74p`, 2026–27: 250 unique players / ten teams, with unchanged scoring, roster rules and IDs. Six completed weeks / 30 matches remain final. Week 7 spans November 30–December 13 and stays in progress. Official points include that active period; reconciliation now records that basis explicitly while W/L/T uses only finals. Unexplained or mixed totals still fail. Fantrax's Week 6 Twin Towers score correction, 1,811 → 1,813, is preserved and reconciles to YTD totals.
- Four ranking imports changed: Hashtag dynasty (392 players; December 1 publication), Smart Draft Board points (25; December 7), Hashtag category ROS and the separate derived YK ROS model (30 each; December 7). Full pools and identity joins verified. Dynasty coverage 249/250. 9cat, NBC and RotoWire unchanged; manual/Dizzle snapshots retained. Known blocked Yahoo/Dizzle and incompatible Fantrax full-season discovery were skipped. Capture dates do not replace publication dates.
- Trades unchanged: 33 current-season rows / 392 canonical transfers / 146 confirmed events. Original pick outcomes and incomplete acquisition history remain uncertain. Lineup plans retain November 9 evidence; current injuries and the full two-week schedule are not reverified. Dated owner mappings retained.
- Validation: 43 Python + 21 JavaScript checks pass, including five new correction/reconciliation tests. October 21 fixtures retained. Repeat rebuild changes zero files. Desktop 1280×900 stats filtering/standings and mobile 390×844 My Team, player details and ROS checks pass without page overflow or console errors. Historical NBA seasons, historical rosters and approved HTML/CSS/JavaScript remain unchanged.

Release is isolated in `private/weekly_runs/2026-12-07/release`, based on published `82664a8`. Original `yk_github` pending feature work remains excluded. Use this released implementation (including both refresh fixes) for the next weekly run; overlap December 6 through the previous New York day, batches ≤7 dates. Private logs, evidence review, handoff and publication receipt live in the December 7 run. Original main still starts at `f8531e0`: integrate remote releases without overwriting unpublished work before feature publication.

---

# Weekly refresh · November 30, 2026

- League `noz9r7uxmphcb74p`, 2026–27: 251 unique roster players across ten teams; unchanged scoring, roster rules and team IDs. Six completed weeks / 30 current matchups reconcile to official W/L/T and points for/against. Week 7 (November 30–December 13) remains in progress. Existing dated owner mappings retained.
- Five ranking imports changed: Smart Draft Board points and the separate Hashtag category ROS / YK ROS model are published November 30. Hashtag dynasty retains its displayed November 7 publication date; 9cat retains October 14. Entire accessible pools validated: 25, 30, 30, 392 and 200 players. Dynasty coverage is 249/251; missing players stay unknown. Formats, horizons and independent models remain separate. NBC/RotoWire unchanged; dated manual sources retained; known Dizzle/Yahoo blocks and incompatible Fantrax full-season view not rediscovered.
- **NBA refresh blocked; last successful November 22 snapshot retained byte-for-byte: 248 games / 474 players.** The November 22–28 batch stopped at November 25 game 401909324: Nique Clifford has missing minutes, didNotPlay=false, active=false and zero counts without a nonparticipation reason. One diagnostic fetch returned the same ambiguity. No DNP/appearance was guessed and no validation was relaxed. No later dates were promoted. Next attempt must resolve this record before advancing the contiguous cutoff; overlap November 22, in batches of at most seven dates.
- Executed trades unchanged at 33 current-season player rows / 392 canonical transfers / 146 confirmed events. No processing-time groups are promoted to complete trades. Historical acquisition and pick uncertainties remain. Lineup plans retain November 9 inputs; current injuries and the new two-week schedule are not verified.
- Validation: 38 Python + 21 JavaScript checks pass, preserving October 21 fixtures and source-reconciled checks. Repeat staged build changes zero files. Desktop 1280×900 standings and mobile 390×844 My Team bubbles, details, and refreshed ROS source selection pass with no page overflow or console errors. Approved HTML/CSS/JS, historical rosters and all NBA stats are unchanged.

Publication uses the isolated `private/weekly_runs/2026-11-30/release` linked worktree based on published `43feeb2`. Original `yk_github` pending feature work is excluded and preserved. Private evidence, blocker details, checks and deployment receipt belong to that run, never public assets. Original main remains based on `f8531e0`; integrate the new remote release before future feature publication without resetting local changes.

---

# Weekly refresh · November 23, 2026

- **NBA:** 248 completed regular-season games / 474 players through November 22, America/New_York (previously 197 / 471). Refreshed November 15–21 and November 22 in bounded batches with correction overlap. Every final game's player points reconcile to official team scores; all 11 YK scoring inputs are present.
- **League:** verified exact `noz9r7uxmphcb74p`, 2026–27, unchanged ten team IDs/names, scoring and roster rules. All 249 unique roster players join Fantrax IDs. Five completed weeks / 25 current-season matchups (345 including saved seasons) reconcile to official W/L/T and points for/against, including the 1,522–1,522 Week 5 tie. Week 6 remains in progress.
- **Transfers:** two new executed rows, Josh Hart from Ball Don't Lie to The Unction and Davion Mitchell in reverse, processed November 17 at 18:30 New York. All prior rows are retained. Current-season rows: 33; canonical deduplicated transfers: 392. Confirmed canonical trade events remain 146: processing-time grouping does not certify a negotiated date or complete package, and no pick outcome is inferred.
- **Rankings:** promoted November 23 Smart Draft Board points (25), Hashtag custom-category ROS (30), and its separate derived YK ROS model (30). Hashtag dynasty, NBC, RotoWire and 9cat rows are unchanged; their prior dates remain. Dizzle/Yahoo blockers and the incompatible Fantrax full-season endpoint were not rediscovered. Last successful and dated manual sources remain intact; capture time is not publication freshness.
- **Validation:** 38 Python + 21 JavaScript checks pass, including unchanged October 21 fixtures and added source-reconciled standings/tie and transfer-row accounting checks. Repeat staged rebuild changes zero public files. Desktop stats filters/standings and mobile My Team bubbles/details pass without overflow or console errors. Source compatibility, missing values, unique roster totals and proportional bubble areas are checked. Approved HTML/CSS/JavaScript are unchanged.
- **Retained gaps:** lineup input captures remain November 9; no refreshed injuries/schedules/plans are claimed. Existing dated owner mappings are retained. Complete claims/drop history, uncertain trade grouping, original pick outcomes and uncertified historical grading inputs remain unresolved.
- **Isolation:** based on published `e57d4ff` in a linked release worktree. The original dirty `yk_github` checkout and pending local UI/trade/history work remain untouched and unpublished. Only reviewed data, refresh checks and coverage notes enter this release; raw authenticated evidence and credentials stay private.

Private run/receipt: `yk_working_copy/private/weekly_runs/2026-11-23/`. Next NBA refresh overlaps November 22 and runs through the previous New York day, at most seven dates per batch. Integrate the latest remote release before publishing pending feature work; do not reset or pull over the original dirty checkout.

---

# Weekly refresh · November 16, 2026

- **NBA:** 197 completed regular-season games / 471 players through November 15, America/New_York (previous release: 146 / 461 through November 8). Bounded batches November 8–14 and November 15 include correction overlap with the published cutoff. Every collected game's player points reconcile to official team totals; all 11 YK scoring inputs are present.
- **League:** exact `noz9r7uxmphcb74p`, 2026–27, unchanged scoring, roster rules and all ten team IDs/names. Reviewed public rosters contain 250 unique players, all joined to Fantrax IDs. Four completed weeks / 20 current-season matchups (340 including saved seasons) reconcile to official W/L/T and points for/against; earlier result corrections are retained. Week 5 remains in progress. Executed trades are unchanged: 31 current-season rows / 390 canonical transfers / 146 recorded events.
- **Rankings:** promoted November 16 Smart Draft Board points (25 players) and Hashtag category ROS / separate YK ROS projection preview (30 each). Hashtag dynasty's changed 392-player list retains the displayed November 7 publication date. NBC, RotoWire and 9cat are unchanged. Dizzle's download failed: retain both dated 450-player imports. Yahoo's known blocker was not retried. The previous Fantrax full-season URL now resolves to ROS with inconsistent displayed GP values and no full-season choice; retain the successful October 21 capture-only model. No partial player pool or changed horizon was promoted; manual sources remain intact.
- **Validation:** 36 Python + 21 JavaScript checks passed, including the unchanged October 21 fixed fixture and source-reconciled current roster/game/period checks. Repeat staged rebuild changed zero public files. Desktop stats filters and standings, mobile My Team bubbles and ranking-detail dialog passed with no page overflow or console errors. Rank compatibility, missing values, roster totals and score-proportional bubble area are covered by checks. HTML/CSS/JavaScript remain byte-identical to the approved published release.
- **Retained gaps:** lineup plans still use November 9 input captures; no fresh schedule/injury/lineup capture is claimed. Owner mappings retain their dated evidence: the blocked public owner endpoint was skipped and automatic approval review blocked the Managers / Email page because it could expose private contact details. Claims/drop history, unresolved picks and uncertified historical grading inputs remain incomplete.
- **Release isolation:** unpublished November 11 refinements and later trade-analysis/history changes in `yk_github` and `yk_working_copy` were preserved. This refresh was built from published `f8531e0` in a linked isolated release worktree. Only reviewed data, this coverage note and four source-reconciled refresh checks are published. No raw authenticated evidence or credentials enter GitHub.

Private run evidence: `yk_working_copy/private/weekly_runs/2026-11-16/`. The publication receipt identifies the release commit. The original dirty checkout is intentionally not reset or pulled; integrate its pending work with this release before a later feature publication. Next refresh overlaps November 15 and runs through the previous New York day in batches of at most seven dates.

---

# Weekly refresh · November 9, 2026

- **NBA:** 146 completed regular-season games / 461 players through November 8, America/New_York, up from 92 / 442. Refreshed November 1–7 and November 8 with correction overlap and bounded requests. All collected player points reconcile to official game scores.
- **League:** verified `noz9r7uxmphcb74p`, 2026–27, unchanged scoring, roster rules and team IDs. All 247 unique players across ten teams reconcile to authenticated roster views and a final public check. Existing owner mappings remain verified evidence; the blocked owner endpoint was not rediscovered. Week 3 adds five completed matchups: 15 current / 335 total, reconciled to official W/L/T and points for/against. Week 4 remains in progress.
- **Rankings:** promoted Hashtag dynasty (392 players, November 7), Smart Draft Board points (25, November 9), and Hashtag category ROS / separate YK ROS model (30, November 9). The changed 200-player 9cat list retains its October 14 publication date; capture time does not imply new publication. Dizzle's two 450-player lists, NBC and RotoWire are unchanged. All 1,287 Fantrax projection rows were reviewed: the 574 positive-GP values are unchanged and retain October 21 capture-only provenance. Manual sources and blocked Yahoo evidence remain intact. Formats, horizons and independent models stay separate.
- **Lineups:** fresh November 9 rosters, positions, injuries, YTD averages, ownership percentages and claims counters rebuild 30 team/matchup plans for November 9–15, 16–22 and 23–29. All 150 games across 30 NBA teams were reviewed; two November 17 game times were corrected. Caps are 55 / 55 / 48, with zero current credited GP for every team. All 232 rostered players with NBA appearances reconcile on GP; twelve small fantasy-point differences (1–3 points) remain source-specific. Fifteen players have no observed GP. Later periods await complete reviewed schedule evidence; no lineups or transactions were submitted.
- **Retained uncertainty:** executed trades remain 31 current-season rows / 390 canonical transfers / 146 events. The 138 archive grade records remain 136 linked plus two aliases, with 25 uncertain side attributions. Historical pick outcomes and repaired paired-season grades remain unresolved; dates are not relabeled as fresh.
- **Validation:** 64 Python and 29 JavaScript checks pass, preserving October 21 baseline fixtures and refreshed source-reconciled checks. All 120 lineup scenario/objective solutions are optimal and legal. Repeat offline rebuild changes zero files. Desktop 1280px filtering and mobile 390px lineup controls pass without page overflow. The initial local preview was unavailable after interruption; restarting its server restored loading. No runtime failures occurred after recovery. Approved design and collectors are unchanged.

Private captures, comparisons, test logs and publication receipt: `yk_working_copy/private/weekly_runs/2026-11-09/`. Next NBA refresh starts November 8 for correction overlap through the previous New York day, in batches of at most seven dates. Raw authenticated evidence and credentials remain excluded from public assets.

---

# Current-data follow-up · November 2, 2026

Supersedes the retained October 29 lineup snapshot noted in the morning refresh below. The approved design is unchanged.

- Refreshed all ten Fantrax rosters, lineup eligibility/status, injuries/expected returns, YTD FP/G and GP, rostered percentages, and weekly claims remaining. All 247 unique IDs exactly match a second public roster check at 17:44 UTC, including a roster change after the morning snapshot. Scoring, season and team IDs are unchanged.
- Rebuilt 40 team/matchup plans: November 2–8, 9–15, 16–22 and 23–29. Expired October 26 plans leave the active selector; immutable old bundles remain available. All 204 scheduled NBA games across 30 teams were rechecked. Current credited GP is verified at zero; matchup caps are 48, 55, 55 and 48. The November 30–December 13 matchup is not included because a complete schedule for that whole period has not been captured.
- Planner averages use the fresh Fantrax YTD scoring view. All 228 roster players with observed NBA games reconcile on GP. Eleven have small FP-total differences (1–3 points) from the independent box-score source; those sources are kept distinct and the differences are recorded privately. The 19 remaining roster players have zero observed GP. NBA results remain complete through November 1: 92 games / 442 players. Standings remain reconciled through Week 2.
- Retried Dizzle and 9cat once successfully. Both 450-player dynasty lists and the 200-player full-season category list are unchanged; October 13/14 publication dates and last successful public snapshots are preserved. Other ranking sources were already checked in today's weekly run. Historical grade inputs and unresolved pick outcomes remain historical/unknown, not relabeled as fresh.
- Validation: approved-input hashes and unique membership reconcile; all 160 points/max-games scenario solutions are optimal and legal. Existing historical fixtures remain unchanged. 64 Python and 29 JavaScript checks pass. Desktop 1280px and mobile 390px controls have no page overflow or runtime errors. Repeat offline rebuild changed zero files. A regression-tested fix makes the planner default to the current matchup instead of skipping to the following week; explicit selections still work. Raw authenticated evidence, budgets and pending claims are excluded from public assets.

Private captures, source comparisons, validation and publication receipt: `yk_working_copy/private/weekly_runs/2026-11-02/stale-refresh/`. Refresh lineups with current roster, injury, period and schedule evidence on future runs; do not change snapshot dates without collecting those inputs.

---

# Weekly refresh · November 2, 2026

Reviewed for the authorized YKHoops/hoops main / docs publication. The approved interface, trade features and lineup planner are preserved.

- **NBA:** 92 completed regular-season games and 442 players through November 1, America/New_York (previously 43 / 400 through October 25). Collected October 25–31, then November 1, with one-day correction overlap. One connection error retained the last successful snapshot; one bounded retry succeeded. Every collected game's player points reconcile to official team scores.
- **League:** target `noz9r7uxmphcb74p`, 2026–27, scoring, roster settings and ten team IDs reverified. 247 unique roster players (previously 244). Existing authenticated owner mappings are retained. Week 2 is complete: ten current-season matchups and 330 total historical/current matches reconcile to official W/L/T and points for/against. Week 3 remains in progress, without counting future 0–0 games as ties.
- **Rankings:** updated Hashtag dynasty (392 players, published October 27), Smart Draft Board YK points (25, November 2), and Hashtag custom-category ROS / separate YK ROS model (30, November 2). Categories, exact/general points, full-season/ROS and derived models remain separate. NBC and RotoWire lists are unchanged. All 1,287 Fantrax projection rows were checked; the 574 positive-GP model is unchanged and retains its October 21 capture-only date. It covers 246/247 roster players; compatible dynasty categories cover 247/247. A second no-ID, zero-GP Jalen Johnson row remains unranked, with no effect on the unique positive-GP pool.
- **Retained evidence:** 9cat and Dizzle timed out once; their October 14 and October 13 sources remain intact. The previously blocked Yahoo source was skipped. Dated manual sources remain intact. The executed-trade view is unchanged at 31 current-season rows; 390 canonical transfers and 146 events are retained. Trade archive accounting remains 136 linked plus two duplicate aliases; 25 side attributions, all 138 original-pick outcomes and repaired paired-season grades remain unresolved. The lineup planner retains its separately reviewed October 29 captures and stale-data warnings; this run does not refresh or execute lineup plans.
- **Validation:** 63 Python and 28 JavaScript checks pass, including source-reconciled rosters, game totals, standings, source compatibility, aggregation and score-proportional bubble area. The October 21 fixed-count fixtures remain unchanged. The October 29 lineup test now uses that capture's explicitly reviewed membership and still rejects unreviewed roster changes; the bubble sum comparison bounds only floating-point addition error. Desktop 1280px stats filtering and mobile 390px standings/bubble details passed with no page overflow or console errors. Repeat offline rebuild changed zero files. No design or collector changes were needed.

Private evidence and deployment receipt: `yk_working_copy/private/weekly_runs/2026-11-02/`. Next NBA refresh starts November 1 for correction overlap, through the previous New York calendar day, in batches of at most seven dates. Continue using explicit approved inputs and staged `scripts/rebuild_public.py`; preserve immutable evaluation and lineup bundles. Complete claims/drops, pre-2022 results, historical operators, pick outcomes, broader independent exact-YK sources and fresh lineup captures remain open.

---

# Trade feature integration · October 26, 2026

Implemented from `TRADE_FEATURE_INTEGRATION_PLAN.md`; the user authorized publication to `YKHoops/hoops` main / docs on October 27, 2026. The blue/white buildless shell is retained.

- Persistent `source/context/trade_event_registry.json` preserves existing event URLs across source reordering and additions. Changed/removed source records and indistinguishable new duplicates require mapping review. The archive edition is pinned; 138 grade rows reconcile to 136 linked records and two duplicate aliases across 146 canonical events. Twenty-five archived rows retain uncertain side attribution.
- `scripts/build_trade_evaluations.py` supplies one versioned contract for historical grades, repaired player improvement and observed NBA production. Historical fields are preserved; missing values remain unknown. Repaired grades retain F=0, require complete matching season evidence and all scoring inputs, and use the documented 10-GP minimum. Comparisons exclude mixed/pick-only and unresolved packages. Owner tables rank only samples with at least three eligible comparisons.
- `grades.html` and the Trades navigation expose shared player/team/My Team, partner, season, asset, method, grade, archived-confidence and coverage filters. Detailed dialogs include linked players, original before/after inputs, eligibility reasons, observed production, isolated dated ranking/projection sources and archived pick paths. Team and player trade lists use the same badges. Existing archived report URLs still work.
- **Evidence limit:** zero repaired comparisons currently qualify. Only the 2025–26 complete counting snapshot is certified; earlier snapshots are rounded with unverified completeness and 2026–27 is ongoing. Archived grades remain browsable, but new report-card GPA and model-gap rankings intentionally stay empty. All 138 original-pick outcomes remain unresolved; the displayed archived transfer associations do not certify protections, final holder or selected player.
- `rebuild_public.py` builds in a temporary workspace and validates before promotion. Immutable evaluation URLs and checksums tie each dashboard to its result bundle; the dashboard moves last. Previous public outputs survive failed builds. Unchanged NBA and ranking inputs retain build/import timestamps; a repeat rebuild changed zero public files. No new endpoint discovery or authentication was needed.
- Validation: 45 Python and 22 JavaScript tests pass. New cases cover stable IDs, duplicates, thresholds, zero/F grades, missing inputs, minimum samples, future seasons, historical operators, incomplete package comparisons, observed game deduplication, archive accounting, source freshness and failed-build preservation. Desktop 1280px and mobile 390px route checks passed with no page overflow or runtime errors. My Team/search/grade filters, modal focus return, historical/repaired/production/projection tabs and pick-path access were exercised. A separate missing-file preview confirmed the trade ledger and base dialog remain usable without evaluations.

Review evidence: `private/trade_integration_before/` and `tests/artifacts/trade-integration/`. Reviewed feature commits: `82a5172` and `89a370c`, based on release `2eabc09`. October 27 publication authorization supersedes the feature-release gate. Subsequent weekly refreshes should retain the integrated evaluation builder and matched output contract. The private publication receipt records the deployed commit and live-file verification; this feature release retains NBA data through October 25.

---

# Weekly refresh · October 26, 2026

This section supersedes dated coverage below. Recurring validated publication is authorized to YKHoops/hoops, `main` / `docs`; the blue/white design is unchanged.

- **Target and rosters:** public league settings verify `noz9r7uxmphcb74p`, season 2026–27, unchanged team IDs and YK scoring. 244 unique roster players across ten teams (previously 233). The reviewed run is selected explicitly by private `target/approved_run.json`; failed/newer unreviewed runs cannot silently become build inputs. Owner mappings and the October 21 verified roster rules are retained; no rollover ID or owner discovery is inferred.
- **NBA results:** 400 players across 43 completed regular-season games, through October 25 in America/New_York (previously 68 / 3). Refreshed October 20–25 with the one-day correction overlap and bounded requests. Every collected game's player points reconcile to both official team scores. A confirmed coach-decision nonparticipant with `MIN=--` is excluded without adding GP; other missing-minute rows still fail validation. The first rejected refresh retained the prior snapshot.
- **League results:** Week 1's five matchups reconcile to official wins, losses, ties, points for and points against. Total historical/current coverage is 65 completed regular-season periods / 325 matches. Week 2 is explicitly in progress; future 0–0 placeholders do not become ties. Displayed coverage and current-period labels now come from data.
- **Rankings:** promoted October 26 Smart Draft Board top-25 and Hashtag 30-player ROS preview, keeping the custom-category list and derived YK model separate. 9cat's revised final four ranks retain its October 14 publication date. Dizzle, NBC, RotoWire, Hashtag dynasty and all 1,287 Fantrax projection rows were compared; unchanged lists retain their original freshness. Fantrax's 574-player model remains capture-only dated October 21 and covers 242/244 current roster players. Dynasty category coverage is 244/244. Manual ALL ACCESS/Lawson lists remain dated historical sources. Prior blocked discovery was not repeated.
- **Trades and uncertainty:** current executed-trade view is unchanged (31 current-season rows); canonical combined transfers remain 390 and reconciled legacy/workbook events remain 146. Claims/drops, pre-2022 results, historical operators and conditional/original pick outcomes remain incomplete. No new ownership or pick outcomes are inferred.
- **Validation:** 32 Python and 16 JavaScript checks pass, plus changed-JavaScript syntax checks. October 21 fixed counts remain baseline regressions, with additional source-reconciled roster/game/period checks. Desktop (1280px) standings and NBA filters, phone (390px) team filter and bubble detail dialog checked without page overflow. Source/horizon coverage, unique roster totals and score-proportional bubble area remain validated. Private evidence, raw authenticated captures and regression snapshots stay outside public assets and GitHub.

Run evidence and publication receipt: `yk_working_copy/private/weekly_runs/2026-10-26/`. Next NBA refresh starts October 25 for one-day overlap, through the previous New York calendar day, in batches of at most seven dates. Continue using the existing offline rebuild after reviewing/promoting inputs. Do not rerun dated bootstrap ranking import scripts over these newer snapshots.

---

# Dashboard repair review · October 21, 2026

Local implementation: `yk_working_copy/`. GitHub review copy: `yk_github/`. Publication authorized by the user on October 21, 2026; this is the approved repair release. The approved buildless blue/white interface and graphics remain in place.

## Completed

- Weekly replay with period scrub/play, cumulative/period points or win percentage, two-team comparison, and linked profiles. All-team history chart supports metric/focus controls and accessible table details.
- Player journey replay uses dated transfers and roster observations, without inferring startup ownership or continuous tenure. Trades expose activity, partner routes, current roster destinations and NBA production; post-trade production counts only collected games after the deal.
- Draft comparisons support two classes, team filters, observed retention and historical ranks. All 123 workbook selections resolve to player identities; this does not resolve original pick lineage or conditional outcomes.
- NBA stats have independent NBA/fantasy seasons, broad available-player coverage, totals/per-game, sorting, search, team/position/availability filters, player histories and roster/profile integration. Shooting percentages use summed makes/attempts. Current results contain three completed October 20 games; no scheduled or live games are treated as final.
- Rankings expose compatible consensus and isolated source views, including dynasty points and a full-season YK model. Equal-weight mean rank remains the consensus rule. Models, unknown points formulas, categories and forecast horizons remain separate. Missing ranks remain unknown.
- Team bubbles use the same source/horizon and 233 unique roster players across ten teams. Score = `100 / (1 + (rank - 1) / 25)`; diameter = `54 * sqrt(score / 100)`, so area is proportional to score. Summed scores are a roster-strength index, not wins or market value. Picks are excluded.

## Coverage before → after

| Measure | Before | Review copy |
|---|---:|---:|
| Indexed players | 440 | 1,131 |
| NBA players 2020–21 / 2021–22 | 216 / 246 | 540 / 605 |
| NBA players 2022–23 / 2023–24 | 289 / 320 | 539 / 572 |
| NBA players 2024–25 / 2025–26 | 348 / 350 | 569 / 575 |
| NBA players 2026–27 | 0 | 68, three final games |
| Completed weekly periods / matchups | 8 / 40 | 64 / 320 |
| Unique reconciled trade events | 138 legacy + 10 workbook | 146 after two duplicate source entries removed |
| Explicit transfer observations | Not integrated | 390, from saved CSVs and 395 authenticated UI rows |
| Workbook draft selections | 123 | 123 matched; outcomes still qualified |
| Verified YK expert ranks | 25 | 25, still a preview |
| Separate full-season YK projection | None | 574; 231/233 current roster players |
| Dynasty points / current general points | Not browsable | Dizzle 450 / RotoWire 200 |

General points formulas remain unverified, so Dizzle and RotoWire are browsed independently. Dizzle covers 233/233 roster players; RotoWire covers 183/233. Fantrax's model lacks positive-GP projections for Cam Whitmore and Leonard Miller. Its date is a capture date, not a known publication date. Hashtag's separate ROS model remains a 30-player preview. ALL ACCESS remains a dated 527-player nine-category dynasty source. The legacy card composite is cumulative statistical production, not an independent dynasty opinion.

## Authenticated verification

Read-only Fantrax UI captures verify target `noz9r7uxmphcb74p`, season 2026–27, ten teams, H2H points, and:

`PTS + REB + 2 AST + 4 STL + 4 BLK + 2 FGM − FGA + FTM − FTA + 3PM − 2 TO`.

Main roster 20, active 10, reserve 10; IR 4 and minors 2 excluded from main limit; maximum five centers. Configured minors eligibility permits any player. Period GP limits are 35–55, prorated, with automatic enforcement set to “Do nothing.” Standings tiebreakers: season points for, tied-team H2H, fewest points against, random. Playoff ties favor higher seed.

All 320 regular-season results reconcile to official team wins, games, points for and points against. Current five Week 1 matchups remain separate and in progress. The 2025–26 final explicitly records Ball Don't Lie 4,429–3,888 Kentucky Fried Guards; champion is no longer inferred or missing. Current display labels and mapped franchise identities agree; exact historical operator transition dates remain uncertain. The Unction uses Jared Sands for 2026–27 and retains its historical franchise key.

Private evidence: `private/fantrax_browser/`, `private/nba_evidence/`, `private/transaction_csv/`. Public normalized fields and hashes only are promoted through `scripts/import_browser_evidence.py`, `build_nba_stats.py`, `recover_league.py`, `repair_data.py` and `rebuild_public.py`. Raw authenticated captures and credentials are excluded from the GitHub update.

## Checks and remaining gaps

28 Python checks and 15 JavaScript checks cover identity, seasons, complete scoring inputs, shooting ratios, final-game deduplication, failed-refresh preservation, official-results reconciliation, source compatibility, missing ranks, roster totals, and bubble area. Twenty final route checks at actual 1,280px desktop and 390px mobile widths found no page overflow; tables/lanes scroll internally. Player bubble dialogs, stats season/filter controls, replay and compare controls, draft comparisons and linked details were exercised. Review images and route results are in `tests/artifacts/`.

Remaining evidence gaps: full claim/drop history; pre-2022 league results; dated historical operator transitions; conditional pick outcomes and original-pick lineage; older daily NBA game histories for complete post-trade production. The current Fantrax draft grid has empty selection slots and cannot resolve picks. Older NBA snapshots retain their original partial/rounded qualifications. Fantrax 2025–26 does not provide 3PA or exact total minutes in the captured views, and current NBA affiliations are not backdated.

No automatic authenticated Fantrax refresh is configured. The validated UI captures can be re-imported offline; their three-page, 1,287-player manifest is intentionally strict and must be updated after checking a changed player pool. Public NBA refresh is bounded to seven dates, one request per endpoint, 20-second timeouts; failed fetches keep the last successful public snapshot. NBA.com/Stats NBA and Basketball Reference attempts were blocked/timed out; ESPN final box scores succeeded. No repeated endpoint probing is needed.

## Reproduce and preview

From this workspace:

```sh
python3 yk_working_copy/scripts/rebuild_public.py
python3 -m unittest discover -s yk_working_copy/tests -p 'test_*.py'
node --test yk_working_copy/tests/*.test.js
python3 -m http.server 8879 --directory yk_working_copy/docs
```

The existing preview server is already running at http://127.0.0.1:8879/ . Rebuild is offline and uses the retained local evidence; it does not publish. For new completed NBA games, run `scripts/refresh_nba_stats.py --start YYYY-MM-DD --end YYYY-MM-DD` within `yk_working_copy` (Python `requests` required). Ranking workbook ingestion additionally uses `openpyxl`. The user approved publishing this reviewed snapshot on October 21, 2026.
