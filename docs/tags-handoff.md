# Tag system handoff

For Nahee, picking up the tagging workload. Written 2026-09-22 by Allena.
The design and rationale are in [tags.md](tags.md); this is state, ownership
and the work queue.

## Progress (Nahee)

- **2026-09-25**: Branch `feature/typed-tags` is now on `origin` (pushed since
  this doc was written; local branch is up to date with it, HEAD at `002b0b3`,
  one commit past this doc's `fbb4622`). No remote-add/bundle step was needed.
  Re-ran verification locally: `check_tags.py` → `OK: 112 games validated (83
  two-player, 29 puzzles)`, derived tags `mex=8, remoteness=110, unsolved=2,
  winby=1` (matches this doc's expected numbers); `pytest tests -q` → 10/10
  pass. Still open: whether the GitHub Action has run now that the branch is
  pushed, and the live-backend checks (need campus network/VPN).
  Next: work queue item 1 (review the 10 `TODO(tags)` games).

## Status

| | |
|---|---|
| Branch | `feature/typed-tags`, commit `fbb4622`, cut from `master` `cd25c7b` |
| Pushed? | **Yes**, as of 2026-09-25 (was no, as of 2026-09-22, when this doc was written) |
| Verified | `scripts/check_tags.py` passes on all 114 games; 10 tests pass; the check exits 1 on a deliberately untagged game. Re-confirmed by Nahee on 2026-09-25. `scripts/probe_backends.py` agrees with every capability flag on the live deployment |
| Not verified | Whether the GitHub Action has run now that the branch is pushed (check `gh`/Actions tab). Dörvön Cag is registered but not deployed, and its GamesmanClassic patch has never been compiled |

~~Nothing you forked contains this branch. Get it before writing any tag code,
or you will rebuild it.~~ Done — branch is pulled and pushed to origin.

```bash
# after Allena pushes:
git remote add upstream https://github.com/GamesCrafters/GamesCraftersUWAPI.git
git fetch upstream feature/typed-tags && git checkout -b typed-tags upstream/feature/typed-tags
# or, from the bundle file Allena sends:
git fetch ../uwapi-typed-tags.bundle feature/typed-tags:typed-tags
```

Run it (macOS/Linux: `bin/` instead of `Scripts/`):

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt pytest
.venv/bin/python scripts/check_tags.py
.venv/bin/python -m pytest tests -q
```

## Who owns what

Proposed, so we don't collide:

| Area | Owner |
|---|---|
| UWAPI tags: schema, validation, CI, backfill | **Nahee** |
| Reviewing the 10 `TODO(tags)` entries | **Nahee** (game-by-game judgment) |
| Merging `ui-update` into Uni `main` | Allena |
| Uni reading tags from the API (week 10) | Allena |
| The `/tags/` response shape | Joint: it's the contract between us. Change it in a PR we both look at. |

## Already decided — please don't redo

- **Four categories** from Alvaro's spec: style, solve, variant, misc.
- **style and misc are typed enums** (`GameStyle`, `MiscTag`), declared per game.
  Free text is rejected. This is what stops the typo drift.
- **solve and variant tags are derived, never hand-entered.** Solve tags come
  from capability flags (`supports_win_by`, `supports_mex`,
  `supports_draw_analysis`, `AbstractVariant.solved`); variant tags come from
  variant names plus `Custom`. Hand-entered solve tags are exactly what broke
  nine games (Mancala tagged Win By with win-by off, Notakto missing Mex, and so on).
- **The API is additive**: `tags` on `/` and `/<game_id>/`, plus `/tags/` for
  the vocabulary. The current frontend is unaffected, so this can merge before
  any Uni change.
- **Validation runs at import**, so a bad registration fails on server start and
  in CI. `UWAPI_TAG_VALIDATION=warn` downgrades it to a log line; CI is always strict.
- **Blocking is not registered, by decision** (2026-11-29). Its only graph
  reachable through `--interact` is the game already on the site as Pong Hau K'i.
  The evidence is in [tags.md](tags.md), "Blocking stays unregistered".

## Open decisions

1. **Puzzle style vocabulary.** Every current style describes two-player play,
   so puzzles carry only derived tags and "untagged" cannot be enforced for
   them. Until the group picks a vocabulary (sliding? placement? path-drawing?),
   10 untagged puzzles stay untagged and filters can't tell puzzles apart.
   This is the biggest open item and it needs the group, not a coder.
2. **Should validation block server startup?** It does now, with the `warn`
   escape hatch. If people deploy by hand, consider requiring the check via
   branch protection so `master` can't get a bad game in the first place.
3. **Variant tag volume.** Marble Circuit has 64 variants, so 64 variant tags.
   The frontend needs to collapse them; they shouldn't all render as chips.
4. **Popular** (from the spec) stays deferred until site analytics exist.

## Work queue

### 1. Review the 10 `TODO(tags)` entries

Eight were marked uncertain by the original author; two (Abalone, Rubik's Magic)
had no entry at all and were given `PARTISAN` because that much is certain.
Each needs a mechanic tag, or confirmation that what's there is right. For a
GamesmanClassic game, `GamesmanClassic/src/m<id>.c` has the rules in its header
comment. Note `kPartizan` in those files is unreliable — several clearly
partisan games declare `kPartizan = FALSE`, which is why parity isn't derived.

| Game | Current style | What to check |
|---|---|---|
| 3-Spot | dartboard, partisan | Is it really placement-only? |
| Abrobad | blocking, partisan | Confirm the win condition is blocking |
| Change! | partisan | No mechanic tag yet |
| Ghost | partisan | Word game; may need no mechanic tag |
| Horses | rearranger, partisan | GamesmanPy game; confirm pieces only move |
| Jan | partisan | No mechanic tag yet |
| Jenga | impartial | Verify impartial: are both players' moves identical? |
| Le Grec | partisan | No mechanic tag yet |
| Abalone | partisan | Needs a mechanic tag; likely majority control |
| Rubik's Magic | partisan | Needs a mechanic tag |

### 2. Verify the capability flags against live backends

Needs the campus network or VPN. For each game, request the start position and
look at the response keys:

**Done** (2026-11-29). `scripts/probe_backends.py` walks the registry, asks a
live API for every game's start position and prints the diff between the
capability flags and the keys the backend actually returns. The public
deployment at `https://nyc.cs.berkeley.edu/universal/v1/` is reachable off
campus, so this no longer needs the VPN:

```bash
python scripts/probe_backends.py                    # all games
python scripts/probe_backends.py --game ponghauki   # one game
```

What the first full run found, and what this branch changed:

- `mex`: 9 games, not 8. ExpanTix returns `mex` and had `supports_mex` off;
  the flag is now on. The other 8 matched.
- `winby`: Othello only, matching the flag.
- `drawLevel`: Pong Hau K'i (`horse` variant 1) and Graph (the "Pure Draw
  Example" variant) return `drawLevel` and `drawRemoteness`. Both now set
  `supports_draw_analysis=True`, so Draw Analysis matches 2 games instead of 0.
- Beeline and Hare and Hounds set `kUsePureDraw = TRUE` in GamesmanClassic but
  their deployed databases return plain draws with no draw level (checked at
  the start position and through ~120 positions of BFS from it). They stay
  untagged until someone re-solves them with the pure-draw solver.
- Orbito sets `kUsePureDraw = TRUE` on `oribito-branch`, but also
  `kLoopy = FALSE`, and `SetSolver` only reaches the pure-draw solver for a
  loopy game. The flag has no effect there; don't tag it on that basis.
- Dörvön Cag (`src/mdorvoncag.c`) is now registered and tagged, but it is not
  deployed, so the probe reports it as "flag on, live off" until the server has
  a solved `mdorvoncag`. See item 5 below.
- Blocking (`src/mblocking.c`) is **not** registered, and shouldn't be: its only
  graph reachable through `--interact` is `meta/default.blk`, which is the same
  five-node graph, starting placement and option set as `src/mhorse.c`, already
  on the site as Pong Hau K'i. Details in [tags.md](tags.md), open question 2.
- 1D Chess and Four Field Kono answer `504` for their start position on the
  live deployment, so their flags are unverified. That's a server problem, not
  a tagging one, but it blocks the probe.

The script exits 1 only when a game returns solve data the registry does not
claim, so it is safe to run each semester.

### 3. Tag the games that have none

Abalone is **done**: its objective is pushing opponent pieces off the board, so
it is now Majority Control + Rearranger + Partisan.

The remaining 10 are puzzles, blocked on decision 1: Stormy Seas, Flow Free,
Hashi, Klotski, Lunar Lockout, Marble Circuit, Snake's Tale, Sokoban (all
Spring 2026), plus Hop N' Drop and Sliding Number Puzzle (2024).

Separately, Uni's `src/models/gameTags.ts` is still the file the deployed site
reads, since the API doesn't serve `tags` until this branch ships. It had no
entry at all for Abalone, Hop N' Drop or Breakthrough, which rendered them with
no chips, and it claimed Win By for Mancala and Mex for Euclid's Game, Odd or
Even and Seven Pennies, none of which the backends return. All 113 live games
now have an entry and the solve chips match the probe.

Breakthrough was registered on `master` after this branch was cut, so it
arrived with no `style=` and failed `validate_registry` the moment CI tested
the merge. It is now tagged rearranger + partisan, which is what makes the
registry 114 games against 113 live: Dorvon Cag is registered but not yet
deployed.

### 5. Finish deploying Dörvön Cag

`mdorvoncag` was a GamesmanClassic module with no UWAPI interface: its
`StringToPosition`, `PositionToAutoGUIString` and `MoveToAutoGUIString` were
no-op stubs, so it could not serve a position or a move. This branch's companion
change to GamesmanClassic implements all three (AutoGUI `x` for Player 1, `o` for
Player 2, `-` for an empty node; placements are A-type buttons, slides are M-type
arrows) and fixes `GenerateMoves`, where the sliding branch for nodes 2 and 4 was
an `else if` chain and so offered only the first legal destination per piece.

Registered here as `dorvoncag` (one variant, `regular`, option 0) with a layout
in `games/image_autogui_data.py`; Uni has `src/models/images/svg/dorvoncag/board.svg`,
a thumbnail and a `gameTags.ts` entry. What is left, and needs someone with
server access:

1. Build `bin/mdorvoncag` from GamesmanClassic `master` with the patch applied.
   Nothing here has been compiled — there is no C toolchain on the machine this
   was written on.
2. Solve it (`kLoopy` + `kUsePureDraw`, so the pure-draw solver runs) and put the
   database where `src/py/server.py` can reach it.
3. Re-run `python scripts/probe_backends.py --game dorvoncag` and confirm the
   start position returns `drawLevel` and `drawRemoteness`. Until then the probe
   reports the flag as unmatched, which is expected rather than a bug.

The fix to `GenerateMoves` changes the game's legal moves, so solve it after the
patch, not before.

### 4. When `ae/specify-win-by-by-variant` merges

That branch moves win-by from the game to the variant. `solve_tags()` in
`games/tags.py` reads `game.supports_win_by`; it should then read per variant.
The Othello work (UWAPI #99) is waiting on that branch too.

## The files

| File | What it holds |
|---|---|
| `games/tags.py` | The enums, `solve_tags` / `variant_tags` / `game_tags`, `vocabulary()`, and `registry_errors` / `validate_registry` |
| `games/models.py` | `style` / `misc` and the capability flags on `Game`; `solved` on `AbstractVariant`; `Game.is_solved` |
| `games/__init__.py` | Per-game `style=` / `misc=` / `supports_mex=`; `validate_registry(games)` at the bottom |
| `server.py` | `tags` on `/` and `/<game_id>/`; the `/tags/` route |
| `scripts/check_tags.py` | The CI entry point; prints the errors and exits 1 |
| `tests/test_tags.py` | 10 tests: validation rules, derivation, API shape |
| `.github/workflows/tags.yml` | Runs the check and the tests on every PR |
| `docs/tags.md` | The schema, migration notes, open questions |

## Gotchas

- **`games/__init__.py` conflicts easily.** The tags are new kwargs inserted
  after each game's `name=` line. Every in-flight game branch touches this file,
  so merge it early rather than late.
- **The repo is CRLF.** Write files with a tool that preserves it; a whole-file
  ending flip makes the diff unreadable.
- **`import games` runs validation**, so a broken registry raises before
  anything else imports. `scripts/check_tags.py` catches it by the `errors`
  attribute rather than the exception type, since the type lives in the package
  that's failing to import.
- **Run tests from the repo root** (`python -m pytest tests -q`), which puts the
  root on `sys.path`.
- **`tags` is a reserved game id** now that `/tags/` exists; validation rejects it.

## Baseline to measure against

From the Week 5 coverage audit, against `gameTags.ts` before this branch:

- 112 registered games: 83 two-player, 29 puzzles.
- 88% had complete tags; 73% had complete tags that survived verification.
- 11 had none; 8 of the 13 games added in 2026 had none.
- 9 games carried tags that contradicted the registry or the backends. Deriving
  solve tags fixes all 9.

Re-running the audit after the backfill is the honest way to show progress.
