# Code ledger: JellyFinPoster

Every tracked source file and the ticket in this repo's tree that accounts for it (MAT-T484; method:
`mindattic-agent-standard/docs/build-up.md`). Regenerate with
`tickets ledger JellyFinPoster`. Rows marked `assigned`
are written by agents and kept on regeneration; a folder row (ending in `/`) covers every file under it.

**Accounted: 5 of 5 files (100%).** Unseated: 0. Unaccounted: 0.

## Assigned

| Path | Ticket | How | Note |
|---|---|---|---|
| `bootstrap.ps1` | JFP-T51 | assigned | History picked JFP-T46 (image upload); the file is Start.bat's one-step setup (Python, deps, .env prompt, first run) -- JFP-T51's own story. |
| `jellyfin_poster.py` | JFP-T57 | assigned | Composition root: implements JFP-T41's five stories (JFP-T42-T46) and JFP-T48's JFP-T19/JFP-T49/JFP-T50 in one file, spanning two closed epics (JFP-T40, JFP-T47); recorded as JFP-T57, their built membrane (R17). |
| `scripts/register_scheduled_task.ps1` | JFP-T8 | assigned | History picked JFP-T51 (already closed); this is exactly the file JFP-T8 retires (Windows task, superseded by the MindAttic.Scheduler job) -- the open removal task accounts for it, not the closed setup story. |

## Every file

| Path | Status | Ticket | From | Other tickets in its history |
|---|---|---|---|---|
| `bootstrap.ps1` | accounted | JFP-T51 | assigned |  |
| `jellyfin_poster.py` | accounted | JFP-T57 | assigned |  |
| `tests/test_library_lookup.py` | accounted | JFP-T14 | history | JFP-T14 |
| `tests/test_vault_settings.py` | accounted | JFP-T19 | history | JFP-T19 |
| `vault.py` | accounted | JFP-T19 | history | JFP-T19 |
