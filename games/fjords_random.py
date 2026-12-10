import random

from .gamesman_py import GamesmanPy
from .models import AbstractVariant


class FjordsRandomVariant(AbstractVariant):
    """
    Plays one of GamesmanPy's solved Fjords boards random1..randomN, picked at
    random on every start. Positions are tagged "<board>:<position>" so later
    requests go back to the same board. The position "<board>:start" gives
    the start position of that board.
    """

    def __init__(self, n_boards: int, name: str = 'Random'):
        super().__init__(name, gui='v3')
        self.n_boards = n_boards

    def start_position(self):
        board = random.randint(1, self.n_boards)
        data = GamesmanPy.start_position('fjords', f'random{board}')
        return {
            'position': f"{board}:{data['position']}",
            'autoguiPosition': data['autoguiPosition'],
        }

    def position_data(self, position: str):
        board, sep, inner = position.partition(':')
        if not sep or not board.isdigit() or not 1 <= int(board) <= self.n_boards:
            return {}
        if inner == 'start':
            # "<board>:start" asks for the start position of that board, so
            # the frontend can open a specific board instead of a random one.
            start = GamesmanPy.start_position('fjords', f'random{board}')
            if not start.get('position'):
                return {}
            inner = start['position']
        data = GamesmanPy.position_data('fjords', f'random{board}', inner)
        if not data:
            return {}
        data['position'] = f"{board}:{data['position']}"
        for move in data.get('moves', []):
            move['position'] = f"{board}:{move['position']}"
        return data
