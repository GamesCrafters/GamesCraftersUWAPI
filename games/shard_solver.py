"""UWAPI provider for locally hosted solved Othello variants."""
import os
import re

import requests
from werkzeug.exceptions import ServiceUnavailable

from .models import DataProvider, REQUEST_TIMEOUT_S

BOARDS = {"4x5": (4, 5), "5x5": (5, 5), "5x6": (5, 6)}
ENABLED = os.environ.get("OTHELLO_VARIANTS", " ".join(BOARDS)).split()
if not set(ENABLED) <= BOARDS.keys():
    raise ValueError("OTHELLO_VARIANTS must list supported space-separated board IDs")


class ShardSolver(DataProvider):
    @staticmethod
    def _fetch(variant, position=""):
        port = int(os.environ.get("OTHELLO_PORT", "8091"))
        url = f"http://127.0.0.1:{port}/othello/{variant}/{position}"
        try:
            response = requests.get(url, timeout=REQUEST_TIMEOUT_S, allow_redirects=False)
            if position and response.status_code == 404:
                return {}
            response.raise_for_status()
            return response.json()
        except (requests.RequestException, ValueError) as exc:
            raise ServiceUnavailable("Othello database unavailable") from exc

    @staticmethod
    def start_position(game_id, variant_id):
        return ShardSolver._fetch(variant_id)

    @staticmethod
    def position_data(game_id, variant_id, position):
        rows, cols = BOARDS[variant_id]
        if len(position) != 2 + rows * cols or not re.fullmatch("[12]_[BW-]+", position):
            return {}
        return ShardSolver._fetch(variant_id, position)
