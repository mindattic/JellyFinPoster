---
layer: release
status: living
---
# JellyFinPoster — Release charter

> The one finish line this repo is working toward. Every open ticket in this repo sits under one of the epics
> below, and every epic is part of the milestone. Work that does not fit is out of scope until this milestone is
> reached (owner, 2026-11-27, MAT-T319).

## 1. What this is
A Python script that redraws the owner's Jellyfin library tiles (Movies, TV Shows, Books, Music) as poster collages
from the server's own artwork, once a day, unattended.

## 2. The milestone: JellyFinPoster unattended refresh {#milestone}
- **Milestone:** MS-35, "JellyFinPoster unattended refresh"
- **Published means:** an internal tool: the nightly MindAttic.Scheduler job `JellyFinPoster.Refresh` runs it from
  this repo (or from the deploy chosen by JFP-T31); source on GitHub.
- **The natural stopping point:** the refresh already works. It is done when it picks the right library when two
  share a type, runs only from the Scheduler (no second Windows task), has a settled deploy story, and the README
  describes it as it is now (Vault settings, Scheduler job). After that it needs no more work.

## 3. Done when (acceptance checks)
1. build — `python -m py_compile jellyfin_poster.py vault.py` passes.
2. exists — no `scripts/register_scheduled_task.ps1` and no `\MindAttic\JellyFinPoster\JellyfinPosterRefresh` task;
   the Scheduler job is the only runner.
3. signoff — the owner sees all four library tiles refreshed by the nightly run.

## 4. Epics, in priority order
| Priority | Epic (ticket) | What it delivers | Features |
|---|---|---|---|
| 900 | JFP-T32 Reliable refresh | Right library when two share a type; Scheduler is the only runner | JFP-T34 Library selection (990), JFP-T35 Scheduler hand-off (980) |
| 800 | JFP-T33 JellyFinPoster 1.0 shipped | Settled deploy plan and a current docs/overview.md | JFP-T36 Ships like every app (890), JFP-T37 Docs current (880, the polish-and-release step) |

The complete product, built and unbuilt, is in [`docs/SPEC.md`](SPEC.md). MS-35 is the finished product: there is no
milestone after it.

## 5. Out of scope
Nothing is deferred: everything outside MS-35 is permanently out of the product and listed under **Never in the
product** in [`docs/SPEC.md`](SPEC.md) §2.2 (layouts and themes, outside artwork, own or non-Windows scheduling,
open-ended loops).

## 6. Current verified state
- Four libraries refresh; Movies/TV sample the whole library (0fa8d09); collection type wins over name (b697d58);
  failures exit nonzero so retries fire, and bootstrap/task wording says daily and all four libraries (0112f9b);
  settings and key come from MindAttic Vault (bce162d).
- MindAttic.Scheduler runs `JellyFinPoster.Refresh` nightly (M.SCHD-T7, closed).

## 7. Decision record
- 2026-11-27 — charter drafted from README/code/git log/tickets; Legion vote: **Approve**, plurality quorum, 9/9 voters, consensus 0.78. Dissent: one voter called the deploy plan and docs non-essential (kept: the deploy decision is a portfolio-wide R: requirement and the README is stale about Vault and the Scheduler).
- Triage: 8 open → done 1 (JFP-T15), duplicate 0, wont-do 3, kept 4; 0 new tasks.
- 2026-11-30 — MAT-T360 consolidation: 10 open → done 0, superseded 0, wont-do 0, kept 10; spec: built 10, active 4,
  next milestones 0 stories (MS-35 is the finished product). JFP-T6 now targets docs/overview.md (the README is a
  generated pointer).