"""Compare each game's solve capability flags against what a live API returns.

Solve tags are derived from `Game.supports_win_by` / `supports_mex` /
`supports_draw_analysis` (see games/tags.py), so a flag that disagrees with the
backend ships a wrong chip. This script asks a running UWAPI for every game's
start position and reports the diff.

    python scripts/probe_backends.py                       # the public deployment
    python scripts/probe_backends.py --base http://localhost:5000/
    python scripts/probe_backends.py --game ponghauki --game graphgame

It is a report, not a gate: a start position only reveals the keys that that
position carries, so a game can legitimately come back "flag on, live off" when
the start position sits outside the relevant part of the search space. Treat
those as "look closer", and the reverse (flag off, live on) as a bug.

Exit status is 1 when any game returns solve data the registry does not claim.
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

from games import games  # noqa: E402

DEFAULT_BASE = 'https://nyc.cs.berkeley.edu/universal/v1/'

# Response key -> the Game attribute that claims the backend provides it.
PROBES = {
    'mex': 'supports_mex',
    'winby': 'supports_win_by',
    'drawLevel': 'supports_draw_analysis',
}


def fetch(base, path, timeout):
    request = urllib.request.Request(base + path, headers={'User-Agent': 'uwapi-probe/1.0'})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode('utf-8'))


def probe_game(base, game_id, max_variants, timeout):
    """Return ({response key: [variant ids that carried it]}, [error strings])."""
    found = {key: [] for key in PROBES}
    errors = []
    try:
        listing = fetch(base, f'{game_id}/', timeout)
    except Exception as e:
        return found, [f'{game_id}/: {type(e).__name__}: {e}']
    for variant in listing.get('variants', [])[:max_variants]:
        variant_id = variant['id']
        try:
            detail = fetch(base, f'{game_id}/{variant_id}/', timeout)
            start = detail.get('startPosition')
            if not start:
                errors.append(f'{game_id}/{variant_id}/: no startPosition')
                continue
            query = urllib.parse.quote(str(start), safe='')
            data = fetch(base, f'{game_id}/{variant_id}/positions/?p={query}', timeout)
        except Exception as e:
            errors.append(f'{game_id}/{variant_id}/: {type(e).__name__}: {e}')
            continue
        blob = json.dumps(data)
        for key in PROBES:
            if f'"{key}"' in blob:
                found[key].append(variant_id)
    return found, errors


def main():
    parser = argparse.ArgumentParser(description='Probe live solve data against the tag flags.')
    parser.add_argument('--base', default=DEFAULT_BASE, help='UWAPI base URL')
    parser.add_argument('--game', action='append', dest='game_ids',
                        help='probe only this game id (repeatable)')
    parser.add_argument('--max-variants', type=int, default=6,
                        help='variants probed per game (default 6)')
    parser.add_argument('--timeout', type=float, default=40.0, help='seconds per request')
    parser.add_argument('--workers', type=int, default=8, help='games probed concurrently')
    args = parser.parse_args()

    base = args.base if args.base.endswith('/') else args.base + '/'
    game_ids = args.game_ids or sorted(games)
    unknown = [game_id for game_id in game_ids if game_id not in games]
    if unknown:
        parser.error('not in the registry: ' + ', '.join(unknown))

    def work(game_id):
        return game_id, probe_game(base, game_id, args.max_variants, args.timeout)

    disagreements, errors = [], []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for game_id, (found, game_errors) in pool.map(work, game_ids):
            errors.extend(game_errors)
            for key, attribute in PROBES.items():
                flag = bool(getattr(games[game_id], attribute))
                if flag != bool(found[key]):
                    disagreements.append((game_id, attribute, key, flag, found[key]))

    print(f'Probed {len(game_ids)} game(s) against {base}')
    undeclared = [row for row in disagreements if not row[3]]
    if disagreements:
        print()
        print('Flag vs. live:')
        for game_id, attribute, key, flag, variants in sorted(disagreements):
            if flag:
                detail = f'no probed variant returned "{key}"'
            else:
                detail = f'"{key}" returned by variant(s) ' + ', '.join(variants)
            print(f'  {game_id:22} {attribute}={str(flag):5} {detail}')
    else:
        print()
        print('Every capability flag matches the live backend.')
    if errors:
        print()
        print(f'Unreachable or malformed ({len(errors)}):')
        for error in errors:
            print(f'  {error}')
    if undeclared:
        print()
        print(f'{len(undeclared)} game(s) return solve data the registry does not claim; fix the flags.')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
