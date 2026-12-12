# Setup status

Access checked October 6, 2026. Local clone points to propanebuzz/propaneintelligence. The Propane Intelligence local project is registered. This setup was prepared from the existing workbook-update chat and the earlier Review Dashboard Data Analysis chat.

- GitHub connector: authenticated as jonmillerc3; repository read access yes, push access no. Local Git uses repository-specific propanebuzz credentials through macOS Keychain. The user completed `git push --dry-run origin HEAD:main` successfully. A subsequent authenticated GitHub API check confirmed login propanebuzz and repository push permission. The connector still selects jonmillerc3 and must not be used for propane writes.
- Gmail connector: propanebuzz@gmail.com confirmed. Search returned forwarded OPIS LP Gas Report with 20261005_opislp.pdf. Standalone read-only Google login verified as propanebuzz@gmail.com; refresh-token exchange succeeded. Downloaded 20261005_opislp.pdf privately (473885 bytes). PDF extraction verified visually against pages 1 and 2 and independently compared with Sheet1 row 2: all three report prices and units. Plan: duplicate/no write.
- Drive: Propane_Analytics.xlsx found, same ID and saved version as prior edit. Daily price file retrieved at its existing ID and currently named Daily Prices.xlsm, not XLSX. Preserve its format and workbook package features. Standalone Drive downloads succeeded for both existing IDs; ZIP integrity checked. No Drive files or emails changed during verification. Do not alter either workbook during setup.
- Local Python validation primitives implemented and tested. Read-only Google integration scripts and strict OPIS extraction/preview implemented; a private dashboard preview is built; no write adapter, live scheduler or public dashboard is deployed.

## GitHub access

Keep the jonmillerc3 connector available for StatPig. Do not invite that account as a workaround. Use local Git for this repository with the propanebuzz token stored privately in macOS Keychain. Repository-local credential settings specify username propanebuzz and useHttpPath=true to separate this repository's credential lookup. Token expiration must be tracked and renewed. Never put tokens in source files, remote URLs, chat, or logs.

## Implementation sequence

1. Recover the approved six-tab redesigned dashboard (fep_dashboard_review.html), not Claude's original dashboard. Prior chat titles: Review Dashboard Data Analysis and Update propane analytics workbook. Verify artifact identity before reusing code. Existing analog scenarios are assumptions to audit, not certified forecasts.
2. Implement read-only Gmail and Drive adapters. For standalone Mac scripts, configure Google OAuth separately with refresh-token storage outside the repository. Do not copy connector credentials or log bearer tokens.
3. Archive original reports outside this public repository. Extract report dates from the report itself; email arrival date may differ. Store source hashes, extraction versions and revision records privately.
4. Dry-run against normal, holiday, partial, revised and duplicate reports. Require all three OPIS prices. The earlier chat mentioned a duplicate 10/5 test row; the current Drive daily workbook has 190 valid dated rows and 190 unique dates. No duplicate was found and no reconciliation edit is needed on this snapshot. No guessing or incomplete writes.
5. Implement same-ID Drive updates with before-write backups, concurrency checks, formula/chart/macro preservation and after-write readback. For XLSM, inspect and retain all package parts, including VBA if present.
6. Build one normalized private dataset, then an explicitly approved public export. Recalculate dependent charts, cards and commentary together. OPIS source reports are never public assets.
7. Only after end-to-end success, configure a single owner of the 8 PM America/Chicago job. Audit the earlier schedule before creating another one. Use retries, catch-up, run locks, retained last-good data and failure alerts. Do not enable live updates merely by changing the configuration flag.

## Dashboard requirements from the prior audit

Prioritize Ready-for-Sale propane. Official demand and imports retain the Propane/Propylene definition. Preserve actual regional series and PADD 4/5 combined flows. Separate daily price as-of dates and weekly EIA dates. Compute monthly averages from every supplied observation and identify month-to-date. Compute export-to-production ratios from matching sums. Label the actual count of baseline seasons. Flag stock-change discrepancies without changing history. Scenarios must expose their assumptions and historical periods, not imply a fixed future week is the true peak. Never infer a bullish signal solely from propane/crude ratios.

Later modules: regional HDD forecasts and observed demand, grain drying with dated moisture evidence and harvest progress, and a Natrium/eastern Ohio regional view. Distinguish measurements from estimates.

## Google authorization status

Cloud project propane-intelligence has Gmail and Drive APIs enabled. Desktop client is configured External/In production. Website information and policy pages were published, and the user completed fresh consent as propanebuzz@gmail.com. scripts/google_login.py defaults to read-only authorization; --drive-write requests Drive write consent while Gmail remains read-only. The saved write scope and canEdit on both configured files have been verified; scripts/check_google_access.py verifies refresh, Gmail profile, workbook downloads, and OPIS PDF download. Client JSON and tokens are stored outside the repository in the private credentials folder. Downloaded reports and workbooks are private. The exposed client secret was replaced privately on October 6, 2026. After the user disabled the old secret, unattended refresh, the propanebuzz Gmail identity, both workbook downloads and the OPIS attachment download passed. Production status and fresh authorization are confirmed. Current scopes permit Drive updates. Scheduled processing remains disabled.

## OPIS parser verification

The parser selects Any Current Month Avg for Conway In-Well and Mont Belvieu TET propane; WTI uses the first contract in the settlement table. Conflicting header dates, changed columns, missing/ambiguous rows and incomplete values stop processing. Explicit no-assessment notices with no price rows skip; other unreadable/empty reports require review. Synthetic fixtures test column/product selection, front-month choice, holiday behavior and date/layout errors. Seventeen tests pass across extraction, analytics and recovery safeguards. Current history contains no missing price cells on dated rows. scripts/preview_opis.py stores source/workbook hashes, private normalized history and a no-write plan outside Git. Real holiday and revised-report examples still need end-to-end validation.


## Work completed while website access is pending

The recovered six-tab design now loads a separately generated private snapshot. It prioritizes Ready-for-Sale stocks, removes the propylene residual from displayed analytics, and includes official Product Supplied, its four-week average, imports and their four-week average, PADD production/imports and five separate PADD Ready-for-Sale stocks. The latest attached EIA sample matches the workbook's corresponding fields. Historical values and formulas are preserved; no workbook writes occurred.

Read-only runs archive source files by SHA-256, check Drive versions before/after downloading, search recent OPIS messages for catch-up, reject conflicting same-date candidates, retry transient requests, prevent overlapping runs and retain last-good data on failure. Monthly averages use complete supplied daily history. Historical stock/build differences remain visible as flags. Observation dates and refresh dates stay separate; stale sources trigger warnings.

Run `.venv/bin/python scripts/run_pipeline.py` to refresh the private preview from existing Drive files and prepare an OPIS update plan. Run `.venv/bin/python scripts/preview_eia.py /path/to/report.pdf` to validate a weekly report against the workbook. The report extractor targets the supplied Tables 1/9 layout and requires review when columns change. Its production/import fields retain EIA's Propane/Propylene definition. PADDs 4/5 flows are combined because the report combines them.

Private run reports are in `../propane-private/state/`; dashboard files are in `../propane-private/dashboard-preview/`. Original reports, source workbooks and credentials stay outside Git. Seventeen Python tests and a mocked-DOM execution check cover the six dashboard tabs. Browser visual verification is still pending.

Before unattended operation: finish Google production authorization, obtain fresh consent with the required write scope, implement and validate same-ID workbook updates with preservation/readback checks, validate real holiday and revised reports, audit existing daily scheduling, configure a failure notification destination, and approve any public data export. The current configuration cannot enable Drive writes by itself. Webflow Designer access is needed for website pages and eventual dashboard embedding, but does not block these local processing checks.


## Daily workbook update adapter

` .venv/bin/python scripts/stage_daily_update.py ` prepares a private candidate from the latest validated read-only run. Duplicate and empty reports produce byte-identical candidates. Daily inserts place complete date/Conway/TET/WTI observations at row 2 and keep the input history newest first. Values are written into the existing numeric input cells, preserving formatting and other workbook components. Changed reports stop for explicit revision review by default. Existing source formulas on the input sheet, Excel tables, or signed packages stop processing rather than being modified blindly.

Cell values are authored through the bundled artifact-tool runtime, then merged into the original package with source numeric/date styles. Every other ZIP part is verified byte-identical, preserving secondary sheets, drawings, relationships, metadata, format and VBA if present. The current daily file contains no formula cells. A synthetic insert on a private copy passed preservation/readback checks; a synthetic VBA part passed unit checks. Native Excel visual verification remains pending.

` .venv/bin/python scripts/apply_daily_update.py ` applies the latest plan only to the configured daily file ID. It checks source version and hash, uses Drive's ETag conditional update, archives a private backup, journals the upload and verifies an exact downloaded-byte match. Uncertain uploads are not automatically retried; unresolved journals block further writes until reviewed. This command is manual and does not enable the recurring schedule. The current real report is a duplicate, so running this command made no changes. A real non-duplicate upload remains untested; mocked upload/readback and conflict tests pass. Thirty-one Python tests pass in total.

Weekly EIA PDF extraction and complete-row staging are available. Do not route a partial EIA record through the daily adapter or append an incomplete MasterData row. Automatic revised-report selection, real holiday end-to-end examples, unattended scheduling and notifications remain deployment work. Website permission descriptions should be updated to reflect Drive write authorization before enabling scheduled writes.


## Weekly update validation and demand-column repair

The supplied eight-page EIA extract contains all required core fields: total and regional stocks, reported build/draw, propane exports, national/regional production, official Product Supplied and four-week average, national/regional imports and four-week average, and national/five-PADD Ready-for-Sale stocks. The parser verifies relevant units and matching Table 9 observation dates, and requires complete fields before authoring.

Inspection found that MasterData J was labeled official Product Supplied but still used the legacy stock-residual formula E-I in rows 2:750. Cached values hid the problem at the latest observation. The same-ID workbook was corrected: all 749 recognized residual formulas/caches were removed, unavailable historical demand left blank, and the supplied week's official Product Supplied stored as a numeric observation. Existing useful formulas and all other ZIP parts were preserved. A private backup, conditional ETag upload, and exact downloaded-byte verification succeeded. A second staging run is now a byte-identical duplicate/no-change.

`scripts/stage_weekly_update.py` prepares a private candidate from the current validated EIA record. `scripts/apply_weekly_update.py` conditionally uploads to the configured weekly workbook only, with its own write journal. Complete new observations fill the next existing template row; incomplete records, revised values, gaps, missing formulas, future/non-Friday dates, or exhausted template capacity stop for review. A synthetic next-week insert populated all 25 required raw inputs and preserved the remaining formulas. No synthetic observations were uploaded. An artifact-tool render of the corrected demand range was inspected. Native Excel recalculation and a real next-week insertion remain pending.

The private dashboard was rebuilt from the saved Drive file and all six tabs passed the offline execution check. It retains the historical stock/build discrepancy flags and stale-source warnings. Automatic EIA fetching, notification delivery and unattended scheduling remain disabled. The published website permission descriptions need to reflect the newly granted Drive write authorization.


## Deployment checkpoint

The user published updated permission descriptions on all three website pages. Google access remains verified after disabling the old OAuth secret. Stable workbook downloads now retry up to three reads when version or modification time changes; continuously changing files still stop processing. Uploads remain conditional and are never blindly retried. Thirty-three Python tests pass. The earlier ChatGPT daily-price schedule must be confirmed inactive before enabling a replacement schedule. Automatic EIA fetching, real new-report write validation, and unattended schedule activation remain pending.


## Nightly workflow preparation

The user confirmed the older ChatGPT daily-price task is paused. A replacement thread heartbeat named Propane Intelligence nightly update (ID propane-intelligence-nightly-update) was created PAUSED for 20:00 local time; America/Chicago must remain the host timezone. It is not an active writer. scripts/nightly_update.py provides one locked entrypoint with fail-fast steps and private run outcomes. Its default read-only catch-up and daily staging passed against real Google sources, with duplicate/no-change results. --apply requires live_updates_enabled=true; the flag remains false. Successful daily uploads are followed by a fresh dashboard read. Weekly automatic retrieval is not implemented in this entrypoint and must not be inferred from a validated stale sample. Thirty-six Python tests pass. Real new-report upload and native Excel verification remain deployment gates.


## Release-time EIA and site deployment preparation

User requested a no-login, unshared-link dashboard hosted from this repository and Wednesday updates starting at 09:31 America/Chicago. The user understands an obtained link remains accessible. EIA Tables 1/9 release CSVs are available at ir.eia.gov/wpsr/table1.csv and table9.csv at the standard 10:30 Eastern release; overview.pdf is not the release-time dependency. pipeline/eia_csv.py extracts all 25 required inputs with strict date, layout, missing-value, region and reconciliation checks. scripts/fetch_eia.py archives both files privately and compares existing observations within PDF stock-rounding precision, without rewriting history. The current September 25 CSV release passed all comparisons. A new complete release must pass weekly staging before writes. Forty tests pass. The official calendar supports holiday release times; 09:31 is an update start target, not a guarantee that delayed EIA data or hosting finishes within a minute.

The user authorized dashboard publication without login. scripts/export_site.py exports the dashboard snapshot with an explicit top-level allowlist, excludes row/cache details, replaces source metadata with market-source labels and hashes, checks for private credential/location/identity markers, and adds noindex/nofollow. docs/index.html and docs/snapshot.js are prepared for GitHub Pages serving main /docs. All six tabs execute using the exported snapshot. No credentials, Gmail data, source reports or original workbooks are included. Site hosting and timed writes are not active yet.

## Active deployment configuration — October 6, 2026

This checkpoint supersedes earlier preparation notes above. Live update gating is enabled after 43 unit checks, private synthetic new-row staging/readback and real duplicate end-to-end daily and weekly workflows passed. Existing workbook IDs and packages are preserved. The first actual new-report upload and native Excel visual verification remain unobserved; guarded conditional upload/readback tests cover the write path. The user authorized the no-login public dashboard. Pages serves main root with a redirect to docs/; .nojekyll bypasses Jekyll. Only exported market observations and dashboard HTML are scheduled for GitHub publication.

Daily entrypoint: .venv/bin/python scripts/nightly_update.py --apply. Weekly entrypoint: .venv/bin/python scripts/weekly_release.py --apply, using the official EIA calendar and complete release CSVs. Daily 20:00 and weekly Wednesday 09:31 America/Chicago, with Thursday 11:01 holiday checks and nightly calendar catch-up, are managed through Codex thread automations. Mac and Codex must remain running and online. Notifications occur for failures, required action, or meaningful changes. Previous ChatGPT price automation remains paused.

## Daily row placement repair — October 7, 2026

The first real insert was saved and read back successfully, but the old planner appended after XML row 999, which was blank and formatted. The user moved October 6 into the visible daily history manually. The corrected planner uses the actual contiguous price history from row 2, sorts complete old and new observations newest first, and authors numeric A:D values into existing styled cells. It does not structurally insert rows or change any other ZIP component. Staging now verifies every historical observation and the newest-first order. Misplaced/gapped history stops for review; duplicates remain byte-identical. All 47 unit tests pass, including formatted blank-row, multiple catch-up, duplicate, and misplaced-history cases. A private copy of the original real workbook passed full staging/readback with 191 records across rows 2–192 and the new record at row 2.

Codex command networking is currently restricted; manual Terminal execution has succeeded, but automatic scheduled network access remains unresolved. Do not claim unattended updates are reliable until a network-enabled scheduled run succeeds.


## User-supplied source refresh — October 22, 2026

Local import of the supplied legacy weekly workbook, daily XLSX and complete EIA PDF produced 202 daily observations through October 21 and 616 weekly observations through October 16. Existing overlapping core values and all saved daily history match. Saved official supplementary history was preserved; latest official demand/import/regional fields come from the PDF. October 2/9 supplementary fields remain unavailable, explicitly warned, without residual-demand substitution. Original workbooks and Drive files were not modified. Sources and pre-import snapshot are archived privately. The import adapter refuses conflicting historical prices/core observations. Forty-nine unit checks and all six dashboard execution checks pass. Export includes only sanitized data and source hashes. GitHub networking remains restricted; local preparation does not establish publication or unattended readiness.


## User-supplied source refresh — November 19, 2026

Imported the supplied legacy weekly workbook and daily XLSX plus the November 13 EIA PDF. Dashboard now contains 221 daily observations through November 18 and 620 weekly observations through November 13. Previously saved prices and core weekly history matched; official historical supplementary fields were retained and latest fields validated against the supplied PDF. Missing supplemental observations for intervening weeks remain null with explicit warnings. Source workbooks and Drive files were not changed. Fifty tests and all six dashboard execution checks passed. Sources and pre-import snapshots remain private. Network publication must be verified separately.


## Supplemental EIA reports — November 19, 2026

The October 23, October 30 and November 6 PDFs each filled 17 missing official demand/import/regional fields in the dashboard. October 16 was a matching duplicate. The user explicitly approved the November 6 Midwest correction from 25.6M to EIA's 24.6M; the other-regions balance was recomputed from 13.6M to 14.6M, preserving national/Gulf totals. Exact before/after values and source hashes are journaled privately. All other saved observations and daily prices are unchanged; no workbook or Drive writes occurred. Only October 2 and October 9 detail gaps remain. Fifty-five tests and all six dashboard execution checks passed. Raw reports remain private. Publication is subject to successful GitHub push.

## Dashboard analytical expansion — November 19, 2026

The dashboard now has ten sections. Additions include a dated daily/weekly change brief; daily price-window filters and sample distribution ranks; complete-window 4/8/12-week flow comparisons and volumes; official Product Supplied/import history with visible gaps; inventory seasonal ranks and extrema; calendar-year price overlays; a full-archive build/draw heatmap; an inspectable market watchlist; regional HDD exposure assumptions; local-only analyst event notes with JSON export; expanded balance sensitivities; selectable historical analog weights; and per-field coverage/freshness and correction history. Equal historical analog weights are the default; optional El Niño weighting is explicitly an assumption.

`dashboard/metrics.js` contains shared analytical rules. `dashboard/enhancements.js` adds the new sections. Build/export and the publisher's explicit file list include both assets. No new market observations, workbook changes, Drive writes, or external-data automation were introduced. Only one verified price year is currently available, so multi-year seasonal price bands remain unavailable. Weather is an assumptions calculator and official-source desk, not an ingested forecast. Event notes are browser-local, unencrypted, and never included in the public snapshot.

Validation: 55 Python tests, analytical edge-case checks (`node tests/check_metrics.cjs`) and the ten-section offline DOM/interaction contract (`node tests/check_dashboard.cjs docs/snapshot.js`). Local visual verification was blocked: the sandbox refused the HTTP server bind, and browser policy forbids file URLs. Do not claim visual browser verification or publication until separately observed. Existing unattended-network limitations remain unchanged.

## Shareable marketing graphics — November 19, 2026

Added Marketing Charts, the second navigation tab, with six 1600×1000 branded visuals: seasonal national inventory, regional year-over-year stock differences, total versus ready-for-sale stocks, export/production four-week year-over-year growth, the changing stock cushion, and indexed propane/crude price momentum. Each SVG embeds a dated source line and interpretation note. Browser controls download self-contained editable SVG or rasterize it to PNG without a server or external renderer. Charts regenerate from the same validated snapshot on future builds. PNG download errors offer SVG as a fallback.

`dashboard/stories.js` is included in build/export/publisher assets. `tests/check_stories.cjs` verifies chart count, arithmetic, dimensions, provenance, escaped markup and missing-value handling. All 55 Python tests and eleven-tab offline checks pass. Six standalone PNGs and SVGs were prepared outside the repository for immediate marketing use and visually inspected; browser download interaction verification awaits deployment. No source observations or workbooks changed.


## User-supplied source refresh — December 11, 2026

Imported the two supplied workbooks read-only: 235 daily observations through December 10 and 623 weekly observations through December 4. All saved daily and core weekly overlaps matched, including the approved November 6 correction. Sources and the pre-import snapshot are archived privately. No Drive or source workbook changes were made. Official demand/import/regional supplement gaps remain October 2/9 and November 20/27/December 4; no values were estimated. Marketing graphics use the new dated snapshot. The late-build Scenario Lab estimate is withheld when no eligible forward peak analogs exist, avoiding a false March-end value after November. All 55 Python tests, eleven-tab execution/interaction checks and six marketing graphic checks passed. Publication and live verification must be confirmed separately.


## Drive history regression protection — December 12, 2026

A network-enabled nightly run completed, but older Drive sources regressed the newer local-import history. Restored the validated December 11 baseline and merged only the new December 11 daily price after checking every overlapping price for conflicts. The dashboard retains 236 daily and 623 weekly observations, inventory through December 4. The replaced private snapshot and recovery outcome are archived privately. Build now rejects incoming sources that omit any saved date or previously validated numeric field, before replacing last-good state. Drive workbooks remain behind the locally supplied history; future automation must stop until sources are reconciled. The weekly calendar check returned no release due.
