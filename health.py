"""Health report for the solver backends, served at /health/.

For each backend, first check that the solver answers at all, then run one
known-answer query (a canary) through the same Variant code that the public
/positions/ route uses. The canary catches the failure that matters most for
us: a solver that is up but can no longer read its solved data.

Canary answers were verified against the live API on 2026-10-29. If a canary
game is removed or re-solved on purpose, update CANARIES in the same change.
The response format is specified in GamesCraftersStatus/docs/DATA_FORMATS.md, and
the design and troubleshooting are in GamesCraftersStatus/docs/HEALTH.md.
"""
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor, wait
from datetime import datetime, timezone

import requests

from games import games

# component id: (game id, variant id, position, expected value, expected remoteness)
CANARIES = {
    'solver-classic': ('0to10by1or2', 'regular', '1_0', 'win', 7),
    'solver-one': ('quixo', '3x3', '1_---------', 'win', 7),
    'solver-puzzles': ('sevenpennies', 'regular', '00000000_9', 'win', 14),
    'solver-py': ('stormyseas', 'beg1', 'oowowwwowowwwooowrwowpwwRwwoPwwwowo7', 'win', 3),
}

# Deliberately loose: with a handful of users we care whether it works, not how
# fast. Down should mean a real user would also have failed (the provider
# timeout for real requests is 60 s), so a busy but working solver is never down.
# Keep LIVENESS < CHECK < the prober's request limit (60 s), so each layer can
# report its own timeout before the layer above gives up.
LIVENESS_TIMEOUT_S = 40
CHECK_TIMEOUT_S = 50  # per backend, liveness plus canary; backends run in parallel
CACHE_TTL_S = 30

# A long-lived pool rather than a `with` block, which would wait on exit for
# checks that are still hanging. Provider requests time out, so a hung check
# holds its thread for at most REQUEST_TIMEOUT_S.
_executor = ThreadPoolExecutor(max_workers=16, thread_name_prefix='health')
_lock = threading.Lock()
_cached = None  # (time.monotonic() when computed, report)


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _safe_word(value) -> str:
    """A value from a solver, made safe to put in the public detail string.

    Real position values are short lowercase words and remoteness is a whole
    number; anything else could be arbitrary text, so it is not copied. Same
    rule as the prober (safe_word in GamesCraftersStatus/prober/probe.py).
    """
    if isinstance(value, bool):
        return 'unexpected'
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str) and re.fullmatch(r'[a-z]{1,12}', value):
        return value
    return 'unexpected'


def _check(component_id: str) -> tuple:
    """Return (status, latency in ms or None, detail) for one backend."""
    game_id, variant_id, position, value, remoteness = CANARIES[component_id]
    variant = games[game_id].variant(variant_id) if game_id in games else None
    if variant is None:
        return 'down', None, f"canary {game_id}/{variant_id} is not registered"
    start = time.monotonic()
    try:
        # Any HTTP response means the solver process is up; whether it can
        # actually serve data is the canary's job.
        requests.get(f"{variant.data_provider.url}health", timeout=LIVENESS_TIMEOUT_S)
    except requests.RequestException as err:
        return 'down', None, f"solver unreachable: {type(err).__name__}"

    data = variant.position_data(position) or {}
    latency_ms = round((time.monotonic() - start) * 1000)
    got = (data.get('positionValue'), data.get('remoteness'))
    if not data:
        return 'down', latency_ms, 'canary returned no data'
    if got[0] is None or got[1] is None:
        return 'down', latency_ms, f"canary mismatch: expected {value}/{remoteness}, got nothing"
    if got != (value, remoteness):
        return 'down', latency_ms, (f"canary mismatch: expected {value}/{remoteness}, "
                                    f"got {_safe_word(got[0])}/{_safe_word(got[1])}")
    if not data.get('moves'):
        return 'down', latency_ms, 'canary returned no moves'
    return 'ok', latency_ms, 'canary ok'


def _run_checks() -> dict:
    futures = {component_id: _executor.submit(_check, component_id) for component_id in CANARIES}
    wait(futures.values(), timeout=CHECK_TIMEOUT_S)
    components = {}
    for component_id, future in futures.items():
        if not future.done():
            status, latency_ms, detail = 'down', None, f"timeout after {round(CHECK_TIMEOUT_S * 1000)} ms"
        elif future.exception():
            status, latency_ms, detail = 'down', None, f"check failed: {type(future.exception()).__name__}"
        else:
            status, latency_ms, detail = future.result()
        components[component_id] = {'status': status, 'latencyMs': latency_ms, 'detail': detail}
    return {'schemaVersion': 1, 'generatedAt': _utc_now(), 'cached': False, 'components': components}


def health_report() -> dict:
    """Return the latest report, rerunning the checks at most every CACHE_TTL_S.

    The lock makes concurrent callers wait for one run instead of each
    starting their own, so repeated calls cost the solvers nothing extra.
    """
    global _cached
    with _lock:
        if _cached and time.monotonic() - _cached[0] < CACHE_TTL_S:
            return {**_cached[1], 'cached': True}
        report = _run_checks()
        _cached = (time.monotonic(), report)
        return report
