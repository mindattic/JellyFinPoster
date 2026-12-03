---
codex: 1
project: JellyFinPoster
code: JFP
layer: stories
status: living
updated: 2026-10-12
---
<!-- GENERATED from MindAttic.Tickets/data/Tickets.db by `tickets db render`. Do not edit: this file is rewritten from the database; change stories and tickets with the tickets CLI. -->

# JellyFinPoster — User Stories
> ✅ done (shipped & tested) · 🟡 partial · ⬜ planned. Every ✅ cites the test.

## Priority backlog
_Nothing recorded yet._

## Tickets
> Permanent log of every change and fix — this repo's ticket system. Rows are append-only: never
> delete or reword one; only move its Status (open → closed / wont-do) and fill in Ref. Status is
> a word, not a glyph, so tickets don't count toward the story index. Keep this section last.

| ID | Date | Type | Status | Summary | Ref |
|---|---|---|---|---|---|
| JFP-T1 | 2026-10-12 | docs | closed | Start the permanent ticket log in USER_STORIES.md | — |
| JFP-T2 | 2026-10-16 | chore | closed | install.ps1 adds this repo's 9 .prose/commands stubs for the shared global commands, so any LLM client finds them | mindattic-agent-standard/install.ps1 run 2026-10-16 |
| JFP-T3 | 2026-10-16 | chore | closed | Bug hunt: run an exhaustive /bughunt over the whole repo and fix every real bug found (each fix under its own fix ticket), then hunt again; close this only when a full pass finds nothing | 9a5f84c |
| JFP-T4 | 2026-10-16 | chore | wont-do | Run the full unit test suite and fix every failure (each under its own fix ticket) until it passes; put the passing run in --ref. No test project: close this wont-do saying so | portfolio reset: open-ended whole-suite rerun loop |
| JFP-T5 | 2026-10-16 | chore | wont-do | Clean up code and docs: remove dead code, stale comments and outdated or duplicated docs, and simplify where behaviour doesn't change (/simplify); tests stay green | portfolio reset: open-ended repo-wide cleanup |
| JFP-T6 | 2026-10-16 | docs | closed | Bring docs/overview.md (the former README; README.md is now a generated wiki pointer) up to date with the code: settings and key in MindAttic Vault (.env only imported once / fallback), the nightly run is the MindAttic.Scheduler job JellyFinPoster.Refresh (no Windows task or register script after JFP-T8), the library pick rule from JFP-T14, and the deploy decided in JFP-T31. | e87e21a |
| JFP-T7 | 2026-10-16 | docs | closed | Update USER_STORIES.md | — |
| JFP-T8 | 2026-10-18 | chore | closed | Retire scripts/register_scheduled_task.ps1 and its README steps (job now in MindAttic.Scheduler M.SCHD-T7) | 3f71a45 |
| JFP-T9 | 2026-10-19 | chore | wont-do | Convert tracked source files to LF line endings via .gitattributes, per HOUSE-LAW-13 (low priority) | — |
| JFP-T10 | 2026-10-20 | docs | closed | Publish JellyFinPoster docs to GitHub Pages via the shared Agency DocFX pipeline: run adopt-docs-site.ps1 (README.md as home page, docs/*.md as articles, API reference only where the code builds in CI), enable Pages with build_type=workflow, set the repo homepage URL, retire tools/build-readme.ps1 and README.htm, confirm the docs Actions run is green and https://mindattic.github.io/JellyFinPoster/ returns 200. Depends on MAT-T8. | — |
| JFP-T11 | 2026-10-20 | fix | closed | bootstrap.ps1 writes .env with a UTF-8 BOM (Windows PowerShell Set-Content -Encoding utf8), so python-dotenv reads the first key as '\ufeffJF_URL' and every run exits 'Missing required environment variable: JF_URL' | 2df67d7 |
| JFP-T12 | 2026-10-20 | fix | closed | Collage rounded corners never show: the mask only sets alpha, and upload's convert('RGB') drops alpha, so the JPEG keeps square poster corners; flatten onto black before saving | f4d0312 |
| JFP-T13 | 2026-10-20 | fix | closed | A non-JSON 200 response (e.g. a reverse proxy login page at JF_URL) makes resp.json() raise outside the try in get_library_item_id/fetch_recent_item_ids, killing the whole run with a traceback that never reaches jellyfin_poster.log under pythonw | 9a5f84c |
| JFP-T14 | 2026-10-20 | feature | closed | Library lookup (get_library_item_id) takes the first VirtualFolder whose CollectionType matches, so with two libraries of one type (e.g. Movies + 4K Movies) the configured JF_*_LIBRARY_NAME / Vault library name cannot pick between them. Prefer a folder matching both CollectionType and the configured name, then the first type match, then a name match; add a pytest test in tests/ covering all three cases. | d4a1e9a |
| JFP-T15 | 2026-10-20 | docs | closed | Stale user-facing text: register_scheduled_task.ps1 registers the task with description 'from trending TMDB titles' (artwork now comes from Jellyfin itself), and bootstrap.ps1 prints 'Setting up hourly scheduled task' and 'Refreshing Movies and TV Shows' though the task is daily and all four libraries refresh | already done: 0112f9b (JFP-T26) daily/all-four-libraries/Jellyfin-artwork wording in bootstrap and task description |
| JFP-T16 | 2026-10-21 | docs | closed | Update USER_STORIES.md | — |
| JFP-T17 | 2026-10-22 | docs | closed | Update USER_STORIES.md | — |
| JFP-T18 | 2026-10-24 | docs | closed | Update USER_STORIES.md | — |
| JFP-T19 | 2026-10-31 | feature | closed | LAMP: move JellyFinPoster's app-level settings and keys to MindAttic.Vault.Desktop (manifest, LoadOrSeed, shared named keys, cog opens Vault) | bce162d tests/test_vault_settings.py (15/15) |
| JFP-T20 | 2026-10-31 | fix | wont-do | bootstrap.ps1 registers its own daily task alongside the Scheduler-managed \MindAttic\Scheduler\JellyFinPoster.Refresh, so posters would refresh twice a day; it should reuse or replace the Scheduler task | dup of JFP-T8 |
| JFP-T21 | 2026-10-31 | chore | closed | Vault tab named after the repo: 'Jellyfin Poster' -> 'JellyFinPoster' | M.VALT-T78 c2b3c40 |
| JFP-T22 | 2026-10-31 | docs | closed | Update USER_STORIES.md | — |
| JFP-T23 | 2026-11-02 | docs | closed | Adopt MindAttic.Agency docs-site pipeline, publish README to GitHub Pages (HOUSE-LAW-14) | — |
| JFP-T24 | 2026-11-02 | fix | closed | Movies/TV poster collages should draw from the whole library, not just recently added items | 0fa8d09 |
| JFP-T25 | 2026-11-02 | fix | closed | Bughunt sweep, two passes: find and fix real bugs across tracked source (user request 2026-11-02) | — |
| JFP-T26 | 2026-11-02 | fix | closed | Fix the open items the 2026-11-02 bughunt left for decision (exit nonzero on library failure, wording) | — |
| JFP-T27 | 2026-11-10 | chore | closed | Crash recovery: commit the command-catalog sync (.agent/commands/*.md) and regenerated docs/USER_STORIES.md left uncommitted by the session crash | — |
| JFP-T28 | 2026-11-10 | chore | closed | Adopt the shared docs-site pipeline: turn on GitHub Pages | — |
| JFP-T29 | 2026-11-17 | docs | closed | Update USER_STORIES.md | — |
| JFP-T30 | 2026-11-24 | fix | wont-do | Hunt the whole repo for real bugs with no time limit and fix every confirmed one | portfolio reset: open-ended exhaustive bughunt loop |
| JFP-T31 | 2026-11-26 | feature | closed | JellyFinPoster has no exe project (it is the Python script jellyfin_poster.py run by Start.bat), so Get-Plan finds nothing to deploy: decide how it ships, either a .agent\publish.json kind script that packages it (e.g. PyInstaller) into R:\MindAttic\Apps\JellyFinPoster\{Debug,Release} plus the shared run menu, or kind none with the reason noted. Outcome: Get-Plan returns that plan and, if it deploys, Redeploy leaves a launching exe in both folders | 305baa6 |
| JFP-T32 | 2026-11-27 | feature | closed | The refresh picks the right libraries and runs only from MindAttic.Scheduler. | children done |
| JFP-T33 | 2026-11-27 | feature | closed | JellyFinPoster 1.0 ships through the standard run path with docs that describe the script as it is | children done |
| JFP-T34 | 2026-11-27 | feature | closed | Pick the configured library when two share a collection type. | children done |
| JFP-T35 | 2026-11-27 | feature | closed | Retire the Windows scheduled task in favour of the Scheduler job. | children done |
| JFP-T36 | 2026-11-27 | feature | closed | JellyFinPoster installs and runs the way every MindAttic program does | children done |
| JFP-T37 | 2026-11-27 | feature | closed | README and BIBLE describe the script as it is. | children done |
| JFP-T38 | 2026-11-29 | feature | closed | Replace the README-rendered GitHub Page with a marketing brochure (.github/brochure.json, shared Agency generator, MAT-T356) | 6327b91 |
| JFP-T39 | 2026-11-29 | chore | closed | README.md becomes the standard short pointer to the repo's MindAttic docs wiki page; its full content moves to docs/overview.md, the wiki front page (MAT-T355) | — |
| JFP-T40 | 2026-11-30 | feature | closed | Built: Library tile refresh | built: MAT-T391 spec |
| JFP-T41 | 2026-11-30 | feature | closed | Built: Collage from Jellyfin artwork | built: MAT-T391 spec |
| JFP-T42 | 2026-11-30 | feature | closed | As the owner, I want the Movies, TV Shows, Books and Music tiles rebuilt as poster collages on every run, so that every Jellyfin client shows fresh tiles. | built: jellyfin_poster.py run(); 9195d40 |
| JFP-T43 | 2026-11-30 | feature | closed | As the owner, I want Movies and TV sampled at random from the whole library and Books and Music from recent additions, so that the tiles show the breadth of the collection. | built: 0fa8d09 (JFP-T24) |
| JFP-T44 | 2026-11-30 | feature | closed | As the owner, I want duplicate posters dropped by content hash and near-blank images rejected, and a library with fewer than 3 usable posters left alone, so that a tile is never broken. | built: 8764a42; JFP-LAW-1 |
| JFP-T45 | 2026-11-30 | feature | closed | As the owner, I want each collage to carry the library name in Noto Sans Bold on a translucent banner with rounded corners, so that tiles read clearly. | built: e844b6a, 923a0af, f4d0312 (JFP-T12) |
| JFP-T46 | 2026-11-30 | feature | closed | As the owner, I want the finished JPEG uploaded as the library Primary image over the Jellyfin API, so that no plugin is needed. | built: upload_library_image(); aa139e7 |
| JFP-T47 | 2026-11-30 | feature | closed | Built: Unattended operation | built: MAT-T391 spec |
| JFP-T48 | 2026-11-30 | feature | closed | Built: Runs unattended | built: MAT-T391 spec |
| JFP-T49 | 2026-11-30 | feature | closed | As the owner, I want any lookup, fetch or upload failure to end the run nonzero, so that the scheduled retries fire. | built: 0112f9b (JFP-T26); JFP-LAW-2 |
| JFP-T50 | 2026-11-30 | feature | closed | As the owner, I want each library found by collection type before display name, and a non-JSON server reply logged instead of crashing, so that the right tile is updated. | built: b697d58 (JFP-T25), 9a5f84c (JFP-T13) |
| JFP-T51 | 2026-11-30 | feature | closed | As the owner, I want Start.bat to install Python requirements, prompt for settings and do a first run, so that setup takes one step. | built: 41db6b5, b2f76fb, 2df67d7 (JFP-T11) |
| JFP-T52 | 2026-11-30 | feature | closed | Built: Brochure page | built: MAT-T391 spec |
| JFP-T53 | 2026-11-30 | feature | wont-do | r | MAT-T360: script slip, junk ticket; replaced by a proper story |
| JFP-T54 | 2026-11-30 | feature | wont-do | s | MAT-T360: script slip, junk ticket; replaced by a proper story |
| JFP-T55 | 2026-11-30 | feature | wont-do | u | MAT-T360: script slip, junk ticket; replaced by a proper story |
| JFP-T56 | 2026-11-30 | feature | closed | As a visitor, I want a one-page brochure for JellyFinPoster, so that I can see what it does. | built: 6327b91 (JFP-T38) |
| JFP-T57 | 2026-12-01 | feature | closed | jellyfin_poster.py is the one script that joins Library tile refresh (JFP-T40/JFP-T41's five stories: JFP-T42-T46) with Unattended operation (JFP-T47/JFP-T48's JFP-T19, JFP-T49, JFP-T50): one file, one entry point, two epics' worth of acceptance. | built membrane; joins JFP-T40 and JFP-T47; comb MAT-T484 |
| JFP-T58 | 2026-12-01 | feature | closed | Picks the right library (JFP-T34/JFP-T14) and runs only from the MindAttic.Scheduler job JellyFinPoster.Refresh (JFP-T35/JFP-T8): prove it with one scheduled run that resolves the correct library and leaves no Windows task behind. | f004afd: live run of 'python jellyfin_poster.py' against the real Jellyfin server (http://100.72.14.170:8096) resolved movies->f137a2dd21bbc1b99aa5c0f6bf02a805 and tvshows->a656b907eb3a73532e40e44b968d0225 via get_library_item_id with no ambiguity (confirmed against a direct /Library/VirtualFolders call: only those two libraries exist on this server, so books/music 'not found' errors are real, not ambiguity bugs); a throwaway mock script (not committed) reproduced an ambiguous two-movies-libraries case and confirmed the JFP-T14 type+name-match logic picks the configured name over the one listed first; Get-ScheduledTask confirmed no task exists under \MindAttic\JellyFinPoster\, only \MindAttic\Scheduler\JellyFinPoster.Refresh (pythonw jellyfin_poster.py, daily), matching MindAttic.Scheduler's jobs.json entry whose 'replaces' field names the old self-registered task path -- the JFP-T8 retirement. Found and fixed one real gap: the module docstring still told readers to use the deleted scripts/register_scheduled_task.ps1; corrected to point at the Scheduler job (commit f004afd). |
| JFP-T59 | 2026-12-01 | feature | closed | Ships through the standard run path (JFP-T36/JFP-T31's deploy plan) with docs that describe that same deploy decision, the Vault settings, the Scheduler job and the library pick rule (JFP-T37/JFP-T6): prove it by running the published Redeploy/run menu and reading the docs match the landed behaviour. | Cross-checked JFP-T31/JFP-T6 against JFP-T36/T37: .agent/publish.json (kind none, reason: ships as Start.bat/bootstrap.ps1 one-time setup plus MindAttic.Scheduler's JellyFinPoster.Refresh WatchDog job running pythonw against this checkout) matches docs/overview.md's Deploy section word for word. Read vault.py against overview.md Configuration section: settings.json path, providers.json named-key pool, import_env_once/resolve Vault-then-env fallback all match. Read get_library_item_id (jellyfin_poster.py:104-134) against overview.md 'How it works' and BIBLE.md 4.2: both-match wins outright, else first type-only match, else first name-only match, else None/log error -- run() turns that into a nonzero exit (sys.exit(1 if run() else 0)) so the Scheduler's RestartCount retry fires, exactly as both docs say. Confirmed no run.ps1/run.bat exist in this repo (consistent with kind none: no Redeploy/run menu applies). Live-ran: dot-sourced MindAttic.Agency\shared\deploy-lib.ps1 and called Get-Plan -repo 'D:\Projects\MindAttic\JellyFinPoster' -- returned $null cleanly ($Error.Count 0, $? true), the designed outcome for a publish.json with kind none (switch hits 'none' { return $null } before ever reaching the no-publish.json heuristic fallback, so this is a found decision, not 'nothing found'). No mismatches found; nothing to fix. JFP-T33's only remaining open child was JFP-T59. |
| JFP-T60 | 2026-12-03 | chore | closed | Commit the regenerated docs/CODE_LEDGER.md before the workspace reset (MAT-T541) | 315d43b |
| JFP-T61 | 2026-12-03 | chore | open | Where a non-epic ticket filed without a parent is seated and flagged, so none enters the plan unseated; move its children to where they really belong | — |
| JFP-T62 | 2026-12-03 | chore | closed | Where a non-epic ticket filed without a parent is seated and flagged, so none enters the plan unseated; move its children to where they really belong | children done |
