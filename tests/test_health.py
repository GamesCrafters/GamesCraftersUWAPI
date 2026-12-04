import time

import pytest
import requests

import health
from games import games
from server import app

ANSWERS = {cid: {'positionValue': c[3], 'remoteness': c[4], 'moves': [{'move': 'm'}]}
           for cid, c in health.CANARIES.items()}


def canary_variant(component_id):
    game_id, variant_id, *_ = health.CANARIES[component_id]
    return games[game_id].variant(variant_id)


@pytest.fixture(autouse=True)
def backends(monkeypatch):
    """Every backend is up and answers its canary correctly unless a test says otherwise."""
    monkeypatch.setattr(health, '_cached', None)
    calls = {'liveness': 0, 'canary': 0}

    def liveness(url, timeout):
        calls['liveness'] += 1
        return object()
    monkeypatch.setattr(health.requests, 'get', liveness)

    for component_id in health.CANARIES:
        def position_data(position, component_id=component_id):
            calls['canary'] += 1
            return dict(ANSWERS[component_id])
        monkeypatch.setattr(canary_variant(component_id), 'position_data', position_data)
    return calls


def answer(monkeypatch, component_id, fn):
    monkeypatch.setattr(canary_variant(component_id), 'position_data', fn)


def test_all_ok():
    report = health.health_report()
    assert report['schemaVersion'] == 1 and report['cached'] is False
    assert set(report['components']) == set(health.CANARIES)
    for component in report['components'].values():
        assert component['status'] == 'ok'
        assert component['detail'] == 'canary ok'
        assert isinstance(component['latencyMs'], int)


def test_wrong_answer_is_down(monkeypatch):
    answer(monkeypatch, 'solver-classic', lambda p: {'positionValue': 'lose', 'remoteness': 3, 'moves': [1]})
    component = health.health_report()['components']['solver-classic']
    assert component['status'] == 'down'
    assert component['detail'] == 'canary mismatch: expected win/7, got lose/3'


def test_mismatch_detail_never_copies_arbitrary_text(monkeypatch):
    # The detail is public, so only short lowercase words and whole numbers are copied from a solver.
    answer(monkeypatch, 'solver-classic', lambda p: {'positionValue': '<b>Traceback: /home/x</b>', 'remoteness': 'DROP TABLE', 'moves': [1]})
    component = health.health_report()['components']['solver-classic']
    assert component['detail'] == 'canary mismatch: expected win/7, got unexpected/unexpected'


def test_missing_value_is_down(monkeypatch):
    answer(monkeypatch, 'solver-py', lambda p: {'moves': [1]})
    component = health.health_report()['components']['solver-py']
    assert (component['status'], component['detail']) == ('down', 'canary mismatch: expected win/3, got nothing')


def test_no_data_is_down(monkeypatch):
    # Providers swallow backend errors and return {}, so this is what a failed query looks like.
    answer(monkeypatch, 'solver-puzzles', lambda p: {})
    component = health.health_report()['components']['solver-puzzles']
    assert (component['status'], component['detail']) == ('down', 'canary returned no data')


def test_no_moves_is_down(monkeypatch):
    answer(monkeypatch, 'solver-py', lambda p: {**ANSWERS['solver-py'], 'moves': []})
    component = health.health_report()['components']['solver-py']
    assert (component['status'], component['detail']) == ('down', 'canary returned no moves')


def test_unreachable_solver_is_down_without_running_canary(monkeypatch, backends):
    def refuse(url, timeout):
        if ':8084/' in url:
            raise requests.ConnectionError('connection refused')
        return object()
    monkeypatch.setattr(health.requests, 'get', refuse)
    report = health.health_report()
    one = report['components']['solver-one']
    assert (one['status'], one['latencyMs'], one['detail']) == ('down', None, 'solver unreachable: ConnectionError')
    assert report['components']['solver-classic']['status'] == 'ok'
    assert backends['canary'] == 3


def test_hung_canary_times_out_without_blocking(monkeypatch):
    monkeypatch.setattr(health, 'CHECK_TIMEOUT_S', 0.2)
    answer(monkeypatch, 'solver-classic', lambda p: time.sleep(1) or ANSWERS['solver-classic'])
    started = time.monotonic()
    report = health.health_report()
    assert time.monotonic() - started < 0.9
    assert report['components']['solver-classic']['detail'] == 'timeout after 200 ms'
    assert report['components']['solver-one']['status'] == 'ok'


def test_crashing_check_is_down(monkeypatch):
    def crash(p):
        raise ValueError('bad json')
    answer(monkeypatch, 'solver-one', crash)
    component = health.health_report()['components']['solver-one']
    assert (component['status'], component['detail']) == ('down', 'check failed: ValueError')


def test_unregistered_canary_is_down(monkeypatch):
    monkeypatch.setitem(health.CANARIES, 'solver-one', ('nosuchgame', 'regular', 'x', 'win', 1))
    component = health.health_report()['components']['solver-one']
    assert (component['status'], component['detail']) == ('down', 'canary nosuchgame/regular is not registered')


def test_report_is_cached(monkeypatch, backends):
    first = health.health_report()
    second = health.health_report()
    assert second['cached'] is True and second['generatedAt'] == first['generatedAt']
    assert backends['canary'] == 4

    monkeypatch.setattr(health, 'CACHE_TTL_S', 0)
    assert health.health_report()['cached'] is False
    assert backends['canary'] == 8


def test_route():
    client = app.test_client()
    response = client.get('/health/')
    assert response.status_code == 200
    assert set(response.get_json()['components']) == set(health.CANARIES)
    assert client.get('/health').status_code == 308
    # The old per-variant /games/health/ route is gone; the path now means "game 'games'".
    assert client.get('/games/health/').get_json() == {'error': 'Invalid Game'}
