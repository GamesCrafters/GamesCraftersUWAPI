from unittest.mock import Mock

import pytest
import requests

from games import games
from games.gamesman_classic import GamesmanClassic
from games.shard_solver import BOARDS, ENABLED, ShardSolver
from server import app


@pytest.mark.parametrize("board", BOARDS)
def test_board(monkeypatch, board):
    if board not in ENABLED:
        pytest.skip("variant disabled by OTHELLO_VARIANTS")
    rows, cols = BOARDS[board]
    get = Mock()
    monkeypatch.setattr(requests, "get", get)
    monkeypatch.setenv("OTHELLO_PORT", "8091")
    start = "1_" + "-" * (rows * cols)
    get.return_value.json.return_value = {"position": start, "autoguiPosition": start + "-"}
    meta = app.test_client().get(f"/othello/{board}/").get_json()
    assert get.call_args.args[0] == f"http://127.0.0.1:8091/othello/{board}/"
    assert meta["startPosition"] == start
    theme = meta["imageAutoGUIData"]["themes"]["regular"]
    assert len(theme["centers"]) == rows * cols + 1
    assert theme["centers"][-1] == [5 * cols, 10 * rows + 5]
    assert theme["background"] == f"othello/shard-{board}.svg"
    get.return_value.status_code = 404
    assert ShardSolver.position_data("othello", board, start) == {}
    assert get.call_args.args[0].endswith(f"/{board}/{start}")


def test_regular_and_malformed(monkeypatch):
    assert games["othello"].variant("regular").data_provider is GamesmanClassic
    get = Mock()
    monkeypatch.setattr(requests, "get", get)
    for invalid in ("1_B", "1_" + "/" * 20, "3_" + "-" * 20):
        assert ShardSolver.position_data("othello", "4x5", invalid) == {}
    get.assert_not_called()
