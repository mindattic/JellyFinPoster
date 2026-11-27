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
| JFP-T6 | 2026-10-16 | docs | open | Bring README.md up to date with the code as it is now: settings and key in MindAttic Vault (.env only imported once / fallback), the nightly run is the MindAttic.Scheduler job JellyFinPoster.Refresh (no Windows task or register script after JFP-T8), the library pick rule from JFP-T14, and the deploy decided in JFP-T31; follow codex-standard/README-STYLE.md. | user request 2026-10-16: approved repo sweep |
| JFP-T7 | 2026-10-16 | docs | closed | Update USER_STORIES.md | — |
| JFP-T8 | 2026-10-18 | chore | open | Retire scripts/register_scheduled_task.ps1 and its README steps (job now in MindAttic.Scheduler M.SCHD-T7) | scheduled-task consolidation 2026-10-18 |
| JFP-T9 | 2026-10-19 | chore | wont-do | Convert tracked source files to LF line endings via .gitattributes, per HOUSE-LAW-13 (low priority) | — |
| JFP-T10 | 2026-10-20 | docs | closed | Publish JellyFinPoster docs to GitHub Pages via the shared Agency DocFX pipeline: run adopt-docs-site.ps1 (README.md as home page, docs/*.md as articles, API reference only where the code builds in CI), enable Pages with build_type=workflow, set the repo homepage URL, retire tools/build-readme.ps1 and README.htm, confirm the docs Actions run is green and https://mindattic.github.io/JellyFinPoster/ returns 200. Depends on MAT-T8. | — |
| JFP-T11 | 2026-10-20 | fix | closed | bootstrap.ps1 writes .env with a UTF-8 BOM (Windows PowerShell Set-Content -Encoding utf8), so python-dotenv reads the first key as '\ufeffJF_URL' and every run exits 'Missing required environment variable: JF_URL' | 2df67d7 |
| JFP-T12 | 2026-10-20 | fix | closed | Collage rounded corners never show: the mask only sets alpha, and upload's convert('RGB') drops alpha, so the JPEG keeps square poster corners; flatten onto black before saving | f4d0312 |
| JFP-T13 | 2026-10-20 | fix | closed | A non-JSON 200 response (e.g. a reverse proxy login page at JF_URL) makes resp.json() raise outside the try in get_library_item_id/fetch_recent_item_ids, killing the whole run with a traceback that never reaches jellyfin_poster.log under pythonw | 9a5f84c |
| JFP-T14 | 2026-10-20 | feature | open | Library lookup (get_library_item_id) takes the first VirtualFolder whose CollectionType matches, so with two libraries of one type (e.g. Movies + 4K Movies) the configured JF_*_LIBRARY_NAME / Vault library name cannot pick between them. Prefer a folder matching both CollectionType and the configured name, then the first type match, then a name match; add a pytest test in tests/ covering all three cases. | — |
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
| JFP-T31 | 2026-11-26 | feature | open | JellyFinPoster has no exe project (it is the Python script jellyfin_poster.py run by Start.bat), so Get-Plan finds nothing to deploy: decide how it ships, either a .agent\publish.json kind script that packages it (e.g. PyInstaller) into R:\MindAttic\Apps\JellyFinPoster\{Debug,Release} plus the shared run menu, or kind none with the reason noted. Outcome: Get-Plan returns that plan and, if it deploys, Redeploy leaves a launching exe in both folders | — |
| JFP-T32 | 2026-11-27 | feature | open | The refresh picks the right libraries and runs only from MindAttic.Scheduler. | — |
| JFP-T33 | 2026-11-27 | feature | open | A settled deploy plan and a README that matches the code. | — |
| JFP-T34 | 2026-11-27 | feature | open | Pick the configured library when two share a collection type. | — |
| JFP-T35 | 2026-11-27 | feature | open | Retire the Windows scheduled task in favour of the Scheduler job. | — |
| JFP-T36 | 2026-11-27 | feature | open | Decide and wire how JellyFinPoster ships. | — |
| JFP-T37 | 2026-11-27 | feature | open | README and BIBLE describe the script as it is. | — |
