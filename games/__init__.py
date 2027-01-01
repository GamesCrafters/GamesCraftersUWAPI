from .models import Game, Variant
from .tags import GameStyle, MiscTag, validate_registry
from .gamesman_classic import GamesmanClassic
from .gamesman_puzzles import GamesmanPuzzles
from .gamesman_one import GamesmanOne
from .gamesman_py import GamesmanPy
from .chess import RegularChessVariant
from .tootandotto import TootAndOtto
from .nim import NimVariant, nim_custom_start
from .dawsonschess import DawsonsChessVariant, dawsonschess_custom_start
from .kayles import KaylesVariant, kayles_custom_start
from .chinesechess import RegularChineseChessVariant
from .Jenga import Jenga
from .EuclidsGame import EuclidsGame
from .Ghost import Ghost
from .fjords_random import FjordsRandomVariant

"""
    All one-player (puzzle) games and two-player games should be
    listed in the `games` dict.

    Note: All keys of the `games` dict (i.e., game ids) should
    only contain lowercase letters and numbers. No underscores,
    spaces, or uppercase letters.
"""

# Breakthrough boards: (variant key, GamesmanOne variant id, (cols, rows,
# pawn rows per side)). Ids follow kBoards in GamesmanOne's breakthrough.c.
# Keys of new boards are "CxR_pP"; the original boards keep their old keys.
# To add a board: append it here and to kBoards, and draw its pictures with
# GamesmanOne's src/games/breakthrough/bt_thumbs.py.
BREAKTHROUGH_BOARDS = [
    ('3x5', 1, (3, 5, 2)), ('4x5', 2, (4, 5, 2)), ('4x6', 3, (4, 6, 2)),
    ('5x5', 4, (5, 5, 2)), ('5x6', 5, (5, 6, 2)),
] + [
    (f'{c}x{r}_p{p}', variant_id, (c, r, p))
    for variant_id, (c, r, p) in enumerate([
        (2, 3, 1), (2, 4, 1), (2, 5, 1), (2, 6, 1),                  # 6-9
        (2, 7, 1), (2, 8, 1), (2, 9, 1), (2, 10, 1),                 # 10-13
        (3, 3, 1), (3, 5, 1), (3, 6, 1), (3, 7, 1),                  # 14-17
        (3, 8, 1), (3, 9, 1), (3, 10, 1),                            # 18-20
        (2, 5, 2), (2, 6, 2), (2, 7, 2), (2, 8, 2), (2, 9, 2), (2, 10, 2),  # 21-26
        (3, 6, 2), (3, 7, 2), (3, 8, 2), (3, 9, 2),                  # 27-30
        (2, 7, 3), (2, 8, 3), (2, 9, 3), (2, 10, 3), (3, 7, 3), (3, 8, 3),  # 31-36
        (2, 9, 4), (2, 10, 4),                                       # 37-38
        (3, 10, 2), (4, 7, 2),                                       # 39-40
        (4, 3, 1), (4, 4, 1), (4, 5, 1), (4, 6, 1),                  # 41-44
        (4, 7, 1), (4, 8, 1), (4, 9, 1), (4, 10, 1),                 # 45-48
        (5, 3, 1), (5, 4, 1), (5, 5, 1), (5, 6, 1), (5, 7, 1),       # 49-53
    ], start=6)
]
# Boards whose databases are not on nyc yet.
BREAKTHROUGH_HIDDEN = set()

games = {

    'stormyseas': Game(
        name='Stormy Seas',
        variants={
            'beg1': Variant(
                name='Beginner 1',
                data_provider=GamesmanPy,
                data_provider_game_id='stormyseas',
                data_provider_variant_id='beg1',
                gui='v3'),
            'beg2': Variant(
                name='Beginner 2',
                data_provider=GamesmanPy,
                data_provider_game_id='stormyseas',
                data_provider_variant_id='beg2',
                gui='v3'),
            'int1': Variant(
                name='Intermediate 1',
                data_provider=GamesmanPy,
                data_provider_game_id='stormyseas',
                data_provider_variant_id='int1',
                gui='v3'),
            'int2': Variant(
                name='Intermediate 2',
                data_provider=GamesmanPy,
                data_provider_game_id='stormyseas',
                data_provider_variant_id='int2',
                gui='v3')
        },
        is_two_player_game=False,
        gui='v3'),

    '0to10by1or2': Game(
        name='0 to 10 by 1 or 2',
        style=(GameStyle.IMPARTIAL,),
        misc=(MiscTag.EDUCATIONAL,),
        supports_mex=True,
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='1210',
                data_provider_variant_id=1,
                gui='v3')
        },
        gui='v3'),

    'sevenpennies': Game(
        name='Seven Pennies',
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='sevenpennies',
                data_provider_variant_id='regular',
                gui='v3')
        },
        is_two_player_game=False,
        gui='v3'),

    '1dchess': Game(
        name='1D Chess',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='1dchess',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'),

    '3spot': Game(
        name='3-Spot',
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='3spot',
                data_provider_variant_id=690,
                gui='v3')
        },
        gui='v3'),

    'abalone': Game(
        name='Abalone',
        style=(GameStyle.MAJORITY_CONTROL, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='abalone',
                data_provider_variant_id=1)
        }
    ),

    'abrobad' : Game(
        name = 'Abrobad' ,
        style=(GameStyle.CONNECTION, GameStyle.DARTBOARD, GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'standard': Variant(
                name = 'Regular',
                data_provider= GamesmanClassic,
                data_provider_game_id = 'abrobad',
                data_provider_variant_id = '0',
                gui = 'v3',)
        },
    gui = 'v3'),

    'achi': Game(
        name='Achi',
        style=(GameStyle.DARTBOARD, GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='achi',
                data_provider_variant_id=2,
                gui='v3')
        },
        gui='v3'),

    'adugo': Game(
        name='Adugo',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            '5x5': Variant(
                name='5x5',
                data_provider=GamesmanClassic,
                data_provider_game_id='adugo',
                data_provider_variant_id=1,
                gui='v2'),
        },
        gui='v2'),

    'allqueenschess': Game(
        name='All Queens Chess',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'standard': Variant(
                name='Standard',
                data_provider=GamesmanClassic,
                data_provider_game_id='allqueenschess',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'
    ),

    'baghchal': Game(
        name='Bagh-Chal',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Standard',
                data_provider=GamesmanClassic,
                data_provider_game_id='baghchal',
                data_provider_variant_id=5,
                gui='v3')
        },
        gui='v3'),

    'beeline': Game(
        name='Beeline',
        style=(GameStyle.CONNECTION, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Standard',
                data_provider=GamesmanClassic,
                data_provider_game_id='beeline',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'),

    'boop': Game(
        name='Boop',
        variants={
            '4x4': Variant(
                name='4x4',
                data_provider=GamesmanPy,
                data_provider_game_id='boop',
                data_provider_variant_id='4x4-3pieces-original',
                gui='v3')
        },
        style=(GameStyle.DARTBOARD, GameStyle.CONNECTION, GameStyle.PARTISAN),
        gui='v3'),

    'bishoppuzzle': Game(
        name='Bishop Puzzle',
        variants={
            v: Variant(
                name='Standard',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='bishoppuzzle',
                data_provider_variant_id=v,
                gui='v3'
            ) for v in ('4x5_8', '4x7_4', '6x7_6')
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'breakthrough': Game(
        name='Breakthrough',
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            # Small board the interactive tutorial plays on (see GamesmanUni's
            # AppGameTutorial.vue). Listed first so new players hit it first.
            '3x4': Variant(
                name='Tutorial · 3x4',
                data_provider=GamesmanOne,
                data_provider_game_id='breakthrough',
                data_provider_variant_id='0',
                gui='v3'
            ),
            # Every other board, sorted by columns, then rows, then pawn rows.
            **{
                key: Variant(
                    name=f'{c}x{r} · {p} row{"s" if p > 1 else ""}',
                    data_provider=GamesmanOne,
                    data_provider_game_id='breakthrough',
                    data_provider_variant_id=str(variant_id),
                    gui='v3'
                )
                for key, variant_id, (c, r, p) in sorted(
                    BREAKTHROUGH_BOARDS, key=lambda board: board[2])
                if variant_id not in BREAKTHROUGH_HIDDEN
            },
        },
        gui='v3'
    ),

    'bug': Game(
        name='Bug',
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanPy,
                data_provider_game_id='bug',
                data_provider_variant_id='regular',
                gui='v3'
            ),
            'misere': Variant(
                name='Reversed',
                data_provider=GamesmanPy,
                data_provider_game_id='bug',
                data_provider_variant_id='misere',
                gui='v3'
            )
        },
        is_two_player_game=True,
        gui='v3'
    ),

    'change': Game(
        name='Change!',
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='change',
                data_provider_variant_id=3,
                gui='v3'
            )
        },
        gui='v3'),

    'chess': Game(
        name='Chess',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'endgame1': RegularChessVariant('K1k1B3/8/8/8/8/8/7N/8 w - - 0 1', name='Endgame 1'),
            'endgame2': RegularChessVariant('8/6R1/6k1/p2pB3/8/8/r7/6K1 b - - 0 1', name='Endgame 2'),
            'start': RegularChessVariant('rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1', name='Start')
        },
        gui='v2'),
    
    'chinesecheckers': Game(
        name='Chinese Checkers',
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='ccheckers',
                data_provider_variant_id=0,
                gui='v3'
            )
        },
        gui='v3'),

    'chinesechess': Game(
        name='Chinese Chess',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'regular': RegularChineseChessVariant()
        },
        gui='v3'),

    'chipschallenge': Game(
        name="Chip\'s Challenge",
        variants= {
            "1": Variant(
                name="Level 1",
                data_provider=GamesmanPy,
                data_provider_game_id='chipschallenge',
                data_provider_variant_id="1",
                gui='v3'
            ),
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'chomp': Game(
        name='Chomp',
        style=(GameStyle.IMPARTIAL,),
        misc=(MiscTag.EDUCATIONAL,),
        supports_mex=True,
        variants={
            '4x7': Variant(
                name='4 Rows, 7 Columns',
                data_provider=GamesmanClassic,
                data_provider_game_id='chomp',
                data_provider_variant_id=36,
                gui='v3'),
            '5x8': Variant(
                name='5 Rows, 8 Columns',
                data_provider=GamesmanClassic,
                data_provider_game_id='chomp',
                data_provider_variant_id=47,
                gui='v3'),
            '8x10': Variant(
                name='8 Rows, 10 Columns',
                data_provider=GamesmanClassic,
                data_provider_game_id='chomp',
                data_provider_variant_id=79,
                gui='v3')
        },
        gui='v3'),

    'chopsticks': Game(
        name='Chopsticks',
        style=(GameStyle.PARTISAN,),
        misc=(MiscTag.EDUCATIONAL,),
        variants={
            '0': Variant(
                name='[Standard] Neither pass-equivalent transfers nor full transfers allowed.',
                data_provider=GamesmanClassic,
                data_provider_game_id='chopsticks',
                data_provider_variant_id=0,
                gui='v3'),
            '1': Variant(
                name='Pass-equivalent transfers allowed. Full transfers not allowed.',
                data_provider=GamesmanClassic,
                data_provider_game_id='chopsticks',
                data_provider_variant_id=1,
                gui='v3'),
            '2': Variant(
                name='Pass-equivalent transfers not allowed. Full transfers allowed.',
                data_provider=GamesmanClassic,
                data_provider_game_id='chopsticks',
                data_provider_variant_id=2,
                gui='v3'),
            '3': Variant(
                name='Both pass-equivalent transfers and full transfers allowed.',
                data_provider=GamesmanClassic,
                data_provider_game_id='chopsticks',
                data_provider_variant_id=3,
                gui='v3'),
        },
        gui='v3'),

    'chungtoi': Game(
        name='Chung-Toi',
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='ctoi',
                data_provider_variant_id=62,
                gui='v3')
        },
        gui='v3'),

    'clobber': Game(
        name='Clobber',
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        variants={
            variant_id: Variant(
                name=variant_id,
                data_provider=GamesmanPy,
                data_provider_game_id='clobber',
                data_provider_variant_id=variant_id,
                gui='v3') for variant_id in ['3x4', '3x6', '5x3', '5x4']
        },
        gui='v3'),

    'clusterfuss': Game(
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        name='Clusterfuss',
        variants={
            variant_id: Variant(
                # '<size>-misere' is the misere variant of board '<size>': the
                # side to move with no checkers left wins instead of losing.
                name=variant_id.replace('-misere', ' Misere'),
                data_provider=GamesmanPy,
                data_provider_game_id='clusterfuss',
                data_provider_variant_id=variant_id,
                gui='v3') for variant_id in [
                    size + mode
                    for mode in ['', '-misere']
                    for size in ['2x2', '2x3', '3x3', '4x4', '4x5', '5x5']]
        },
        gui='v3'),

    'clocksolitaire': Game(
        name='Clock Solitaire',
        variants= {
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='clocksolitaire',
                data_provider_variant_id='regular',
                gui='v3'),
            'pattern4': Variant(
                name='Pattern 4',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='clocksolitaire',
                data_provider_variant_id='pattern4',
                gui='v3'),
            'pattern7': Variant(
                name='Pattern 7',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='clocksolitaire',
                data_provider_variant_id='pattern7',
                gui='v3'),
            'pattern10': Variant(
                name='Pattern 10',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='clocksolitaire',
                data_provider_variant_id='pattern10',
                gui='v3'),
            'pattern12': Variant(
                name='Pattern 12',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='clocksolitaire',
                data_provider_variant_id='pattern12',
                gui='v3')
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'connect4': Game(
        name='Connect 4',
        style=(GameStyle.CONNECTION, GameStyle.PARTISAN),
        variants={
            '6x6': Variant(
                name='6x6',
                data_provider=GamesmanClassic,
                data_provider_game_id='connect4',
                data_provider_variant_id=1,
                gui='v3'),
            '6x7': Variant(
                name='6x7',
                data_provider=GamesmanClassic,
                data_provider_game_id='connect4',
                data_provider_variant_id=2,
                gui='v3')
        },
        gui='v3'),
    
    'connect4twist': Game(
        name='Connect 4 Twist and Turn',
        style=(GameStyle.CONNECTION, GameStyle.DARTBOARD, GameStyle.PARTISAN),
        variants={
            '4x4': Variant(
                name='4x4',
                data_provider=GamesmanClassic,
                data_provider_game_id='connect4twist',
                data_provider_variant_id=1,
                gui='v3'),
            '4x5': Variant(
                name='4x5',
                data_provider=GamesmanClassic,
                data_provider_game_id='connect4twist',
                data_provider_variant_id=2,
                gui='v3'),

        },
        gui='v3'),

    'dao': Game(
        name='Dao',
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='dao',
                data_provider_variant_id=0,
                gui='v3'),
        },
        gui='v3'),

    'dawsonschess': Game(
        name='Dawson\'s Chess',
        style=(GameStyle.IMPARTIAL,),
        supports_mex=True,
        variants={
            str(i): DawsonsChessVariant(i, str(i)) for i in range(5, 10)
        },
        custom_variant=dawsonschess_custom_start,
        gui='v3'),

    'dinododgem': Game(
        name='Dino Dodgem',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='dinododgem',
                data_provider_variant_id=151,
                gui='v3')
        },
        gui='v3'),

    'dodgem': Game(
        name='Dodgem',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='dodgem',
                data_provider_variant_id=2,
                gui='v3')
        },
        gui='v3'),

    'domineering': Game(
        name='Domineering',
        style=(GameStyle.DARTBOARD, GameStyle.PARTISAN),
        misc=(MiscTag.EDUCATIONAL,),
        variants={
            '4': Variant(
                name='4x4',
                data_provider=GamesmanClassic,
                data_provider_game_id='domineering',
                data_provider_variant_id=0,
                gui='v3'),
            '5': Variant(
                name='5x5',
                data_provider=GamesmanClassic,
                data_provider_game_id='domineering',
                data_provider_variant_id=1,
                gui='v3'),
            '6': Variant(
                name='6x6',
                data_provider=GamesmanClassic,
                data_provider_game_id='domineering',
                data_provider_variant_id=2,
                gui='v3')
        },
        gui='v3'),

    'dorvoncag': Game(
        name='Dörvön Cag',
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        supports_draw_analysis=True,
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='dorvoncag',
                data_provider_variant_id=0,
                gui='v3'),
        },
        gui='v3'),

    'dragonsandswans': Game(
        name='Dragons & Swans',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            '1': Variant(
                name='1 Dragon',
                data_provider=GamesmanClassic,
                data_provider_game_id='swans',
                data_provider_variant_id=1,
                gui='v3'),
            '2': Variant(
                name='2 Dragons',
                data_provider=GamesmanClassic,
                data_provider_game_id='swans',
                data_provider_variant_id=5,
                gui='v3'),
            '3': Variant(
                name='3 Dragons',
                data_provider=GamesmanClassic,
                data_provider_game_id='swans',
                data_provider_variant_id=9,
                gui='v3'),
            '4': Variant(
                name='4 Dragons',
                data_provider=GamesmanClassic,
                data_provider_game_id='swans',
                data_provider_variant_id=13,
                gui='v3')
        },
        gui='v3'),

    'dshogi': Game(
        name='Dōbutsu shōgi',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanOne,
                data_provider_game_id='dshogi',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'),

    'euclidsgame': Game(
        name="Euclid's Game",
        style=(GameStyle.IMPARTIAL,),
        misc=(MiscTag.EDUCATIONAL,),
        variants={
            'regular': EuclidsGame()
        },
        gui='v2'),

    'expantix': Game(
        name='ExpanTix',
        style=(GameStyle.CONNECTION, GameStyle.PARTISAN),
        supports_mex=True,
        variants={
            '3': Variant(
                name='3x3',
                data_provider=GamesmanClassic,
                data_provider_game_id='expantix',
                data_provider_variant_id=3,
                gui='v3'),
            '4': Variant(
                name='4x4',
                data_provider=GamesmanClassic,
                data_provider_game_id='expantix',
                data_provider_variant_id=4,
                gui='v3'),
            '5': Variant(
                name='5x5',
                data_provider=GamesmanClassic,
                data_provider_game_id='expantix',
                data_provider_variant_id=5,
                gui='v3')
            },
        gui='v3'
        ),

    'fivefieldkono': Game(
        name='Five Field Kono',
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name="Tie if you can't move",
                data_provider=GamesmanClassic,
                data_provider_game_id='fivefieldkono',
                data_provider_variant_id=0,
                gui='v3'),
            'delta': Variant(
                name="Lose if you can't move",
                data_provider=GamesmanClassic,
                data_provider_game_id='fivefieldkono',
                data_provider_variant_id=1,
                gui='v3'),
            'omega': Variant(
                name="Win if you can't move",
                data_provider=GamesmanClassic,
                data_provider_game_id='fivefieldkono',
                data_provider_variant_id=2,
                gui='v3')
        },
        gui='v3'),

    'fjords': Game(
        name='Fjords',
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanPy,
                data_provider_game_id='fjords',
                data_provider_variant_id='regular',
                gui='v3'),
            'random': FjordsRandomVariant(n_boards=50),
        },
        style=(GameStyle.BLOCKING, GameStyle.DARTBOARD, GameStyle.PARTISAN),
        gui='v3'),

    'flowfree': Game(
        name='Flow Free',
        variants={
            variant_id: Variant(
                name=f'Puzzle {variant_id.upper()}',
                data_provider=GamesmanPy,
                data_provider_game_id='flowfree',
                data_provider_variant_id=variant_id,
                gui='v3') for variant_id in ['a', 'b', 'c', 'd', 'e', 'f']
        },
        is_two_player_game=False,
        gui='v3'),

    'fourfieldkono': Game(
        name='Four Field Kono',
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'standard': Variant(
                name='Standard',
                data_provider=GamesmanClassic,
                data_provider_game_id='kono',
                data_provider_variant_id=1096,
                gui='v3')
        },
        gui='v3'),

    'forestfox': Game(
        name='Forest Fox',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='forestfox',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'),

    'foxandhounds': Game(
        name='Fox and Hounds',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='foxes',
                data_provider_variant_id=1,
                gui='v3')
        },
        gui='v3'),

    'ghost': Game(
        name='Ghost',
        style=(GameStyle.PARTISAN,),
        variants = {
            str(c): Ghost(minimum_length = int(c)) for c in range(3, 7)
        },
        gui='v3'
    ),

    'gobbletgobblers': Game(
        name='Gobblet Gobblers',
        style=(GameStyle.DARTBOARD, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='regular',
                data_provider=GamesmanOne,
                data_provider_game_id='gobbletg',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'),

    'graphgame': Game(
        name='Graph',
        style=(GameStyle.IMPARTIAL,),
        misc=(MiscTag.EDUCATIONAL,),
        supports_mex=True,
        supports_draw_analysis=True,
        variants={
            '0': Variant(
                name='10 to 0 by 1 or 2',
                data_provider=GamesmanClassic,
                data_provider_game_id='graphgame',
                data_provider_variant_id=1,
                gui='v3'),
            '1': Variant(
                name='Pure Draw Example',
                data_provider=GamesmanClassic,
                data_provider_game_id='graphgame',
                data_provider_variant_id=0,
                gui='v3'),
            '2': Variant(
                name='Various Primitives',
                data_provider=GamesmanClassic,
                data_provider_game_id='graphgame',
                data_provider_variant_id=2,
                gui='v3'),
        },
        gui='v3'),

    'towersofhanoi': Game(
        name="Towers of Hanoi",
        variants= {
            v: Variant(
                name=f"{v.split('_')[0]} Rod{'' if v.split('_')[0] == '1' else 's'} & {v.split('_')[1]} Disk{'' if v.split('_')[1] == '1' else 's'}",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='towersofhanoi',
                data_provider_variant_id=v,
                gui='v3'
            ) for v in (f'{x}_{y}' for x in range(3, 5) for y in range(1, 9))
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'hadron': Game(
        name='Hadron',
        style=(GameStyle.DARTBOARD, GameStyle.BLOCKING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='5x5 (Regular)',
                data_provider=GamesmanClassic,
                data_provider_game_id='hadron',
                data_provider_variant_id=5,
                gui='v3'),
            '3x3': Variant(
                name='3x3',
                data_provider=GamesmanClassic,
                data_provider_game_id='hadron',
                data_provider_variant_id=1,
                gui='v3'),
        },
        gui='v3'),

    'hareandhounds': Game(
        name='Hare and Hounds',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            's-hounds-first': Variant(
                name='Small, Hounds First',
                data_provider=GamesmanClassic,
                data_provider_game_id='haregame',
                data_provider_variant_id=1,
                gui='v3'),
            's-hare-first': Variant(
                name='Small, Hare First',
                data_provider=GamesmanClassic,
                data_provider_game_id='haregame',
                data_provider_variant_id=2,
                gui='v3'),
            'm-hounds-first': Variant(
                name='Medium, Hounds First',
                data_provider=GamesmanClassic,
                data_provider_game_id='haregame',
                data_provider_variant_id=3,
                gui='v3'),
            'm-hare-first': Variant(
                name='Medium, Hare First',
                data_provider=GamesmanClassic,
                data_provider_game_id='haregame',
                data_provider_variant_id=4,
                gui='v3'),
            'l-hounds-first': Variant(
                name='Large, Hounds First',
                data_provider=GamesmanClassic,
                data_provider_game_id='haregame',
                data_provider_variant_id=5,
                gui='v3'),
            'l-hare-first': Variant(
                name='Large, Hare First',
                data_provider=GamesmanClassic,
                data_provider_game_id='haregame',
                data_provider_variant_id=6,
                gui='v3')
        },
        gui='v3'),

    'hashi': Game(
        name='Hashi',
        variants={
            '4x4': Variant(
                name='4x4',
                data_provider=GamesmanPy,
                data_provider_game_id='hashi',
                data_provider_variant_id='4x4',
                gui='v3'
            ),
            **{
                f'6x6_lvl{i}': Variant(
                    name=f'6x6_lvl{i}',
                    data_provider=GamesmanPy,
                    data_provider_game_id='hashi',
                    data_provider_variant_id=f'6x6_lvl{i}',
                    gui='v3'
                ) for i in range(1, 5)
            }
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'hexapawn': Game(
        name="Hexapawn",
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        misc=(MiscTag.EDUCATIONAL,),
        variants={
            '0': Variant(
                name='Length 3',
                data_provider=GamesmanClassic,
                data_provider_game_id='hexapawn',
                data_provider_variant_id=0,
                gui='v3',
            ),

            '1': Variant(
                name='Length 4',
                data_provider=GamesmanClassic,
                data_provider_game_id='hexapawn',
                data_provider_variant_id=1,
                gui='v3',
            ),
            '2': Variant(
                name='Length 5',
                data_provider=GamesmanClassic,
                data_provider_game_id='hexapawn',
                data_provider_variant_id=2,
                gui='v3',
            ),

            '3': Variant(
                name='Length 6',
                data_provider=GamesmanClassic,
                data_provider_game_id='hexapawn',
                data_provider_variant_id=3,
                gui='v3',
            ),

            '4': Variant(
                name='Length 3 Misere',
                data_provider=GamesmanClassic,
                data_provider_game_id='hexapawn',
                data_provider_variant_id=4,
                gui='v3',
            ),

            '5': Variant(
                name='Length 4 Misere',
                data_provider=GamesmanClassic,
                data_provider_game_id='hexapawn',
                data_provider_variant_id=5,
                gui='v3',
            ),
            '6': Variant(
                name='Length 5 Misere',
                data_provider=GamesmanClassic,
                data_provider_game_id='hexapawn',
                data_provider_variant_id=6,
                gui='v3',
            ),

               '7': Variant(
                   name='Length 6 Misere',
                   data_provider=GamesmanClassic,
                   data_provider_game_id='hexapawn',
                   data_provider_variant_id=7,
                   gui='v3',
               ),

                '8': Variant(
                   name='Length 3 Compulsory Capture',
                   data_provider=GamesmanClassic,
                   data_provider_game_id='hexapawn',
                   data_provider_variant_id=8,
                   gui='v3',
               ),

                '9': Variant(
                   name='Length 4 Compulsory Capture',
                   data_provider=GamesmanClassic,
                   data_provider_game_id='hexapawn',
                   data_provider_variant_id=9,
                   gui='v3',
               ),
           },
           gui='v3',
       ),

    'hobaggonu': Game(
        name="Ho-Bag Gonu",
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='hobaggonu',
                data_provider_variant_id=0,
                gui='v3',
            ),
        },
        gui='v3',
    ),

    'horses': Game(
        name="Horses",
        style=(GameStyle.DARTBOARD, GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanPy,
                data_provider_game_id='horses',
                data_provider_variant_id='regular',
                gui='v3',
            ),
            'misere': Variant(
                name='Misere',
                data_provider=GamesmanPy,
                data_provider_game_id='horses',
                data_provider_variant_id='misere',
                gui='v3',
            ),
        },
        gui='v3',
    ),

    'rota': Game(
        style=(GameStyle.DARTBOARD, GameStyle.REARRANGER, GameStyle.PARTISAN),
        name="Rota",
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanPy,
                data_provider_game_id='rota',
                data_provider_variant_id='regular',
                gui='v3',
            ),
            'center': Variant(
                name='Through the Center',
                data_provider=GamesmanPy,
                data_provider_game_id='rota',
                data_provider_variant_id='center',
                gui='v3',
            ),
            'four': Variant(
                name='4 Pieces Each',
                data_provider=GamesmanPy,
                data_provider_game_id='rota',
                data_provider_variant_id='four',
                gui='v3',
            ),
        },
        gui='v3',
    ),

    'hopndrop': Game(
        name="Hop N' Drop",
        variants= {
            "map1": Variant(
                name="Map 1",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='hopndrop',
                data_provider_variant_id="map1",
                gui='v3'
            )
        },
        is_two_player_game=False
    ),

    'jan': Game(
        name="Jan",
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            '4x4': Variant(
                name='4x4',
                data_provider=GamesmanClassic,
                data_provider_game_id='jan',
                data_provider_variant_id='1',
                gui='v3',
            ),
        },
        gui='v3',
    ),

    'jenga': Game(
        name='Jenga',
        style=(GameStyle.IMPARTIAL,),
        variants={
            "regular" : Jenga()
        },
        gui='v3'),

    'joust': Game(
        name='Joust',
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        variants={
            '4x4': Variant(
                name='4x4',
                data_provider=GamesmanClassic,
                data_provider_game_id='joust',
                data_provider_variant_id=288751,
                gui='v3'),
            '5x4': Variant(
                name='5x4',
                data_provider=GamesmanClassic,
                data_provider_game_id='joust',
                data_provider_variant_id=297501,
                gui='v3')
        },
        gui='v3'),

    'kayles': Game(
        name='Kayles',
        style=(GameStyle.IMPARTIAL,),
        misc=(MiscTag.EDUCATIONAL,),
        supports_mex=True,
        variants={
            str(i): KaylesVariant(i, str(i)) for i in range(5, 10)
        },
        custom_variant=kayles_custom_start,
        gui='v3'),
    
    'kaninariebi': Game(
        name='Kani Nari Ebi',
        variants={
            # Only the solved same-type bonding variants. The data provider
            # variant id is the GamesmanClassic option number.
            variant_id: Variant(
                name=name,
                data_provider=GamesmanClassic,
                data_provider_game_id='kaninariebi',
                data_provider_variant_id=option,
                gui='v3')
            for variant_id, name, option in (
                ('3x5', '3×5', 3),
                ('4x5', '4×5', 5),
                ('5x3', '5×3', 4),
            )
        },
        style=(GameStyle.PARTISAN,),
        gui='v3'),

    'kaooa': Game(
        name='Kaooa',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanOne,
                data_provider_game_id='mkaooa',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'),

    'klotski': Game(
        name='Klotski',
        variants={
            'donkey': Variant(
                name='Donkey',
                data_provider=GamesmanPy,
                data_provider_game_id='klotski',
                data_provider_variant_id='donkey',
                gui='v3'),
            'pennant': Variant(
                name='Pennant',
                data_provider=GamesmanPy,
                data_provider_game_id='klotski',
                data_provider_variant_id='pennant',    
                gui='v3')
        },
        is_two_player_game=False,
        gui='v3'),

    'konane': Game(
        name='Kōnane',
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        variants={
            '4x4': Variant(
                name='4x4',
                data_provider=GamesmanClassic,
                data_provider_game_id='konane',
                data_provider_variant_id=0,
                gui='v3'),
            '4x5': Variant(
                name='4x5',
                data_provider=GamesmanClassic,
                data_provider_game_id='konane',
                data_provider_variant_id=1,
                gui='v3'),
            '5x5': Variant(
                name='5x5',
                data_provider=GamesmanClassic,
                data_provider_game_id='konane',
                data_provider_variant_id=2,
                gui='v3'),
            '5x6': Variant(
                name='5x6',
                data_provider=GamesmanClassic,
                data_provider_game_id='konane',
                data_provider_variant_id=3,
                gui='v3'),
        },
        gui='v3'),

    'legrec': Game(
        name='Le Grec',
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'advancement-comparison': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='legrec',
                data_provider_variant_id=0,
                gui='v3'),
            'stuck-player-wins': Variant(
                name='Stuck Player Wins',
                data_provider=GamesmanClassic,
                data_provider_game_id='legrec',
                data_provider_variant_id=1,
                gui='v3'),
            'stuck-player-loses': Variant(
                name='Stuck Player Loses',
                data_provider=GamesmanClassic,
                data_provider_game_id='legrec',
                data_provider_variant_id=2,
                gui='v3')
        },
        gui='v3'),

    'lewthwaitesgame': Game(
        name="Lewthwaite's Game",
        style=(GameStyle.BLOCKING, GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'standard': Variant(
                name='Standard',
                data_provider=GamesmanClassic,
                data_provider_game_id='lewth',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'),

    'lgame': Game(
        name='L-game',
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='Lgame',
                data_provider_variant_id=2,
                gui='v3')
        },
        gui='v3'),

    'lightsout': Game(
        name='Lights Out',
        misc=(MiscTag.EDUCATIONAL,),
        variants={
            v: Variant(
                name=f'{v}x{v}',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='lightsout',
                data_provider_variant_id=v,
                gui='v3'
            ) for v in '2345678'
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'lite3': Game(
        name='Lite 3',
        style=(GameStyle.DARTBOARD, GameStyle.PARTISAN),
        variants={
            'three-in-a-row': Variant(
                name='Three-In-A-Row Wins',
                data_provider=GamesmanClassic,
                data_provider_game_id='lite3',
                data_provider_variant_id=1,
                gui='v3'),
            'surround': Variant(
                name='Surround Wins',
                data_provider=GamesmanClassic,
                data_provider_game_id='lite3',
                data_provider_variant_id=2,
                gui='v3'),
            'both': Variant(
                name='Three-In-A-Row and Surround BOTH win',
                data_provider=GamesmanClassic,
                data_provider_game_id='lite3',
                data_provider_variant_id=3,
                gui='v3')
        },
        gui='v3'),

    'lunarlockout': Game(
        name='Lunar Lockout',
        variants={
            ui_name: Variant(
                name=ui_name,
                data_provider=GamesmanPy,
                data_provider_game_id='lunarlockout',
                data_provider_variant_id=internal_name,
                gui='v3'
            )
            for ui_name, internal_name in {
                "Beginner_1": "beginner-1",
                "Beginner_2": "beginner-2",
                "Easy_16": "easy-16",
                "Easy_17": "easy-17",
                "Medium_28": "medium-28",
                "Medium_29": "medium-29",
                "Hard_34": "hard-34",
                "Hard_35": "hard-35",
            }.items()
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'mancala': Game(
        name='Mancala',
        style=(GameStyle.MAJORITY_CONTROL, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='mancala',
                data_provider_variant_id=1)
        }
    ),

    'marblecircuit': Game(
        name='Marble Circuit',
        variants={
            f'ch{i}': Variant(
                name=f'Challenge {i}',
                data_provider=GamesmanPy,
                data_provider_game_id='marble_circuit',
                data_provider_variant_id=f'ch{i}',
                gui='v3')
            for i in range(1, 65)
        },
        is_two_player_game=False,
        gui='v3'),

    'mutorere': Game(
        name='Mū Tōrere',
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Standard',
                data_provider=GamesmanClassic,
                data_provider_game_id='tore',
                data_provider_variant_id=2,
                gui='v3'),
            'misere': Variant(
                name='Misere',
                data_provider=GamesmanClassic,
                data_provider_game_id='tore',
                data_provider_variant_id=1,
                gui='v3')
        },
        gui='v3'),

    'neutron': Game(
        name='Neutron',
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Home Row Wins',
                data_provider=GamesmanOne,
                data_provider_game_id='neutron',
                data_provider_variant_id="0",
                gui='v3'
            ),
            '1': Variant(
                name='Reverse Goal',
                data_provider=GamesmanOne,
                data_provider_game_id='neutron',
                data_provider_variant_id=1,
                gui='v3'
            ),
            '2': Variant(
                name='Neutron Moves One Square',
                data_provider=GamesmanOne,
                data_provider_game_id='neutron',
                data_provider_variant_id=2,
                gui='v3'
            ),
            '3': Variant(
                name='All Pieces Move One Square',
                data_provider=GamesmanOne,
                data_provider_game_id='neutron',
                data_provider_variant_id=3,
                gui='v3'
            ),
            '4': Variant(
                name='Pieces Move One Square, Neutron Slides',
                data_provider=GamesmanOne,
                data_provider_game_id='neutron',
                data_provider_variant_id=4,
                gui='v3'
            )
        },
        gui='v3'),

    'nim': Game(
        name='Nim',
        style=(GameStyle.IMPARTIAL,),
        misc=(MiscTag.EDUCATIONAL,),
        supports_mex=True,
        variants={
            s: NimVariant(p, s) for p, s in (
                ((2, 3, 5, 7), '2_3_5_7'),
                ((3, 3, 3), '3_3_3'),
                ((1, 2, 3, 4, 5), '1_2_3_4_5'),
                ((7, 8, 11, 13, 15), '7_8_11_13_15'),
                ((1, 3, 5, 7, 9, 10), '1_3_5_7_9_10')
            )
        },
        custom_variant=nim_custom_start,
        gui='v3'),

    'ninemensmorris': Game(
        name="Nine Men's Morris",
        style=(GameStyle.BLOCKING, GameStyle.DARTBOARD, GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name="Nine Men's Morris",
                data_provider=GamesmanClassic,
                data_provider_game_id='369mm',
                data_provider_variant_id=12,
                gui='v3'
            ),
            '6mmNoFly': Variant(
                name="Six Men's Morris",
                data_provider=GamesmanClassic,
                data_provider_game_id='369mm',
                data_provider_variant_id=6,
                gui='v3'
            )
        },
        gui='v3'),

    'notakto': Game(
        name='Notakto',
        style=(GameStyle.DARTBOARD, GameStyle.IMPARTIAL),
        misc=(MiscTag.EDUCATIONAL,),
        supports_mex=True,
        variants={
            'regular': Variant(
                name='1 Board',
                data_provider=GamesmanClassic,
                data_provider_game_id='notakto',
                data_provider_variant_id=0,
                gui='v3'),
            'board2': Variant(
                name='2 Boards',
                data_provider=GamesmanClassic,
                data_provider_game_id='notakto',
                data_provider_variant_id=1,
                gui='v3'),
            'board3': Variant(
                name='3 Boards',
                data_provider=GamesmanClassic,
                data_provider_game_id='notakto',
                data_provider_variant_id=2,
                gui='v3')
        },
        gui='v3'),

    'npuzzle': Game(
        name='Sliding Number Puzzle',
        variants={
            '3': Variant(
                name='8-Puzzle',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='npuzzle',
                data_provider_variant_id='3',
                gui='v3')
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'eightball': Game(
        name='Diamond 8-Ball',
        variants={
            '3': Variant(
                name='8-Ball Puzzle',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='eightball',
                data_provider_variant_id='3',
                gui='v3')
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'nqueens': Game(
        name='N Queens Puzzle',
        variants={
            v: Variant(
                name=f'{v} Boards',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='nqueens',
                data_provider_variant_id=v,
                gui='v3'
            ) for v in '4567879'
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'nutictactoe': Game(
        name='Nu Tic-Tac-Toe',
        style=(GameStyle.DARTBOARD, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='5x4',
                data_provider=GamesmanClassic,
                data_provider_game_id='nuttt',
                data_provider_variant_id=1740,
                gui='v3')
        },
        gui='v3'),

    'oddoreven': Game(
        name='Odd or Even',
        style=(GameStyle.IMPARTIAL,),
        misc=(MiscTag.EDUCATIONAL,),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='ooe',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'
    ),

    'onitama': Game(
        name='Onitama',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            # The data provider variant id is the GamesmanClassic option number.
            '3x4': Variant(
                name='3x4',
                data_provider=GamesmanClassic,
                data_provider_game_id='onitama',
                data_provider_variant_id=1,
                gui='v3'),
            # Hidden until the solved 4x4 data is on nyc.
            # '4x4': Variant(
            #     name='4x4',
            #     data_provider=GamesmanClassic,
            #     data_provider_game_id='onitama',
            #     data_provider_variant_id=3,
            #     gui='v3')
        },
        gui='v3'
    ),

    'othello': Game(
        name='Othello',
        style=(GameStyle.MAJORITY_CONTROL, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='othello',
                data_provider_variant_id=136,
                gui='v3')
        },
        gui='v3',
        supports_win_by=True
    ),

    'orbito': Game(
        name='Orbito',
        style=(GameStyle.MAJORITY_CONTROL, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='orbito',
                data_provider_variant_id='0',
                gui='v3',
            ),
            'inner-sq-clockwise': Variant(
                name='Inner Clockwise',
                data_provider=GamesmanClassic,
                data_provider_game_id='orbito',
                data_provider_variant_id='1',
                gui='v3',
            ),
            'opp-adjacent': Variant(
                name='Diagonal Moves',
                data_provider=GamesmanClassic,
                data_provider_game_id='orbito',
                data_provider_variant_id='2',
                gui='v3',
            ),
            'misere': Variant(
                name='Misere Version',
                data_provider=GamesmanClassic,
                data_provider_game_id='orbito',
                data_provider_variant_id='3',
                gui='v3',
            ),
            'diagonal-and-rotation': Variant(
                name='Diagonal Movies and Inner Clockwise',
                data_provider=GamesmanClassic,
                data_provider_game_id='orbito' ,
                data_provider_variant_id='4',
                gui='v3',
            )
        },
        gui='v3',
        is_two_player_game=True,
        custom_variant=False
        ),

    'pegsolitaire': Game(
        name='Peg Solitaire',
        variants= {
            v: Variant(
                name=v.title(),
                data_provider=GamesmanPuzzles,
                data_provider_game_id='pegsolitaire',
                data_provider_variant_id=v,
                gui='v3'
            ) for v in ('triangle', 'star', 'trapezoid')
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'pancakes': Game(
        name="Pancakes",
        variants={
            '5': Variant(
                name='5',
                data_provider=GamesmanPy,
                data_provider_game_id='pancakes',
                data_provider_variant_id='5',
                gui='v3'),
            '6': Variant(
                name='6',
                data_provider=GamesmanPy,
                data_provider_game_id='pancakes',
                data_provider_variant_id='6',
                gui='v3'),
            '7': Variant(
                name='7',
                data_provider=GamesmanPy,
                data_provider_game_id='pancakes',
                data_provider_variant_id='7',
                gui='v3'),
            '8': Variant(
                name='8',
                data_provider=GamesmanPy,
                data_provider_game_id='pancakes',
                data_provider_variant_id='8',
                gui='v3'),
        },
        is_two_player_game=False,
        gui='v3'),

    'ponghauki': Game(
        name="Pong Hau K'i",
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        supports_draw_analysis=True,
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='horse',
                data_provider_variant_id=1,
                gui='v3'),
        },
        gui='v3'),

    'quarto': Game(
        name='Quarto',
        style=(GameStyle.DARTBOARD, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='quarto',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'),

    'quickchess': Game(
        name='Quick Chess',
        style=(GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='quickchess',
                data_provider_variant_id=1,
                gui='v3')
        },
        gui='v3'),

    'quickcross': Game(
       name='Quick Cross',
       style=(GameStyle.CONNECTION, GameStyle.DARTBOARD, GameStyle.PARTISAN),
       variants={
           'regular': Variant(
               name='Regular',
               data_provider=GamesmanClassic,
               data_provider_game_id='qx',
               data_provider_variant_id=9,
               gui='v3',
            ),
       },
       gui='v3'),

    'quixo' : Game(
        name = 'Quixo' ,
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            '5x5': Variant(
                name = '5x5',
                data_provider=GamesmanOne,
                data_provider_game_id = 'quixo' ,
                data_provider_variant_id = '0' ,
                gui = 'v3',
            ),
            '4x4': Variant(
                name = '4x4',
                data_provider=GamesmanOne,
                data_provider_game_id = 'quixo' ,
                data_provider_variant_id = '1' ,
                gui = 'v3',
            ),
            '3x3': Variant(
                name = '3x3',
                data_provider=GamesmanOne,
                data_provider_game_id = 'quixo' ,
                data_provider_variant_id = '2' ,
                gui = 'v3',
            ),
        },
    gui = 'v3'),

    'rubikscube': Game(
        name="Rubik's Cube",
        variants={
            '2x2x2': Variant(
                name='2x2x2',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='rubikscube',
                data_provider_variant_id='2x2x2',
                gui='v2'
            )
        },
        is_two_player_game=False,
        gui='v2'
    ),

    'rubiksmagic': Game(
        name="Rubik's Magic",
        style=(GameStyle.CONNECTION, GameStyle.DARTBOARD, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='rubiksmagic',
                data_provider_variant_id=0,
                gui='v3')
            },
        gui='v3'),

    'rushhour': Game(
        name="Rush Hour",
        variants={
            v: Variant(
                name=v.title(),
                data_provider=GamesmanPuzzles,
                data_provider_game_id='rushhour',
                data_provider_variant_id=v,
                gui='v3'
            ) for v in ('basic', 'easy', 'medium', 'hard', 'expert')
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'sim': Game(
        name='Sim',
        style=(GameStyle.CONNECTION, GameStyle.IMPARTIAL),
        misc=(MiscTag.EDUCATIONAL,),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='sim',
                data_provider_variant_id=1,
                gui='v3')
        },
        gui='v3'),

    'shifttactoe': Game(
        name='Shift Tac Toe',
        style=(GameStyle.DARTBOARD, GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'default': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='stt',
                data_provider_variant_id=2,
                gui='v2')
        },
        gui='v2'),

    'slide5': Game(
        name="Slide-5",
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name="[Standard] Creating a 5-in-a-Row for both players counts as a win for the player who did so.",
                data_provider=GamesmanClassic,
                data_provider_game_id='slide5',
                data_provider_variant_id=0,
                gui='v3'
            ),
            'ties': Variant(
                name="Creating a 5-in-a-Row for both players results in the game ending in a tie.",
                data_provider=GamesmanClassic,
                data_provider_game_id='slide5',
                data_provider_variant_id=1,
                gui='v3'
            )
        },
        gui='v3'),

    'snake': Game(
        name='Snake',
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='snake',
                data_provider_variant_id=1,
                gui='v3')
            },
        gui='v3'),

    'snakestale': Game(
        name="Snake's Tale",
        variants={
            v: Variant(
                name=v.replace('lvl', 'Level '),
                data_provider=GamesmanPy,
                data_provider_game_id='snakestale',
                data_provider_variant_id=v,
                gui='v3') for v in ['lvl1', 'lvl2', 'lvl3', 'lvl4', 'lvl5']
        },
        is_two_player_game=False,
        gui='v3'),

    'spinout': Game(
        name='Spinout',
        variants={
            '5_piece': Variant(
                name='5 Pieces',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='spinout',
                data_provider_variant_id="5_piece",
                gui='v3')
            },
        is_two_player_game=False,
        gui='v3'),
    
    'sokoban': Game(
        name='Sokoban',
        variants={
            **{
                f'{v}': Variant(
                    name=f'Level {v}',
                    data_provider=GamesmanPy,
                    data_provider_game_id='sokobaniq',
                    data_provider_variant_id=f'{v}',
                    gui='v3'
                )
                for v in [1, 2, 3, 4, 6, 7, 8, 9, 10]
            },
            **{
                f'{v}': Variant(
                    name=f'Level {v}',
                    data_provider=GamesmanPy,
                    data_provider_game_id='sokobanlarge',
                    data_provider_variant_id=f'{v}',
                    gui='v3'
                )
                for v in [11] # Remove variant 5 until arrows fixed
            },
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'solitairechess': Game(
        name='Solitaire Chess',
        variants= {
           v: Variant(
                name=v.title(),
                data_provider=GamesmanPuzzles,
                data_provider_game_id='solitairechess',
                data_provider_variant_id=v,
                gui='v3') for v in ('1', '2', '3','4','5','6','7','8','9','10')
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'squaredance': Game(
        name='Square Dance',
        style=(GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='squaredance',
                data_provider_variant_id=7,
                gui='v3')
            },
        gui='v3'),

    'squirrels': Game(
        name="Squirrels Go Nuts",
            variants= {
                'starter': Variant(name='Starter',
                    data_provider=GamesmanPuzzles,
                    data_provider_game_id='squirrels',
                    data_provider_variant_id='starter',
                    gui='v3'),
                'junior': Variant(name='Junior',
                    data_provider=GamesmanPuzzles,
                    data_provider_game_id='squirrels',
                    data_provider_variant_id='junior',
                    gui='v3'),
                'expert': Variant(name='Expert',
                    data_provider=GamesmanPuzzles,
                    data_provider_game_id='squirrels',
                    data_provider_variant_id='expert',
                    gui='v3'),
                'master': Variant(name='Master',
                    data_provider=GamesmanPuzzles,
                    data_provider_game_id='squirrels',
                    data_provider_variant_id='master',
                    gui='v3'),
                'wizard': Variant(name='Wizard',
                    data_provider=GamesmanPuzzles,
                    data_provider_game_id='squirrels',
                    data_provider_variant_id='wizard',
                    gui='v3'),
            },
        is_two_player_game=False,
        gui='v3'
        ),

    'tactix': Game(
        name='TacTix',
        style=(GameStyle.IMPARTIAL,),
        supports_mex=True,
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='tactix',
                data_provider_variant_id=1,
                gui='v3')
            },
        gui='v3'
        ),

    'tantfant': Game(
        name='Tant Fant',
        style=(GameStyle.BLOCKING, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='tantfant',
                data_provider_variant_id=1,
                gui='v3')
            },
        gui='v3'
        ),

    'tantrix': Game(
        name="Tantrix",
        variants= {
            "3_0_0": Variant(
                name="3_0_0",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='tantrix',
                data_provider_variant_id="3_0_0",
                gui='v3'
            ),
            "2_2_0": Variant(
                name="2_2_0",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='tantrix',
                data_provider_variant_id="2_2_0",
                gui='v3'
            ),
            "2_2_1": Variant(
                name="2_2_1",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='tantrix',
                data_provider_variant_id="2_2_1",
                gui='v3'
            ),
            "2_2_2": Variant(
                name="2_2_2",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='tantrix',
                data_provider_variant_id="2_2_2",
                gui='v3'
            ),
            "2_4_1": Variant(
                name="2_4_1",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='tantrix',
                data_provider_variant_id="2_4_1",
                gui='v3'
            ),
            "4_2_2": Variant(
                name="4_2_2",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='tantrix',
                data_provider_variant_id="4_2_2",
                gui='v3'
            ),
            "4_4_1": Variant(
                name="4_4_1",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='tantrix',
                data_provider_variant_id="4_4_1",
                gui='v3'
            ),
            "4_4_2": Variant(
                name="4_4_2",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='tantrix',
                data_provider_variant_id="4_4_2",
                gui='v3'
            ),
            "2_6_2": Variant(
                name="2_6_2",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='tantrix',
                data_provider_variant_id="2_6_2",
                gui='v3'
            ),
            "5_4_1": Variant(
                name="5_4_1",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='tantrix',
                data_provider_variant_id="5_4_1",
                gui='v3'
            ),
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'teeko' : Game(
        name = 'Teeko' ,
        style=(GameStyle.DARTBOARD, GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'standard': Variant(
                name = 'Standard',
                data_provider=GamesmanOne,
                data_provider_game_id = 'teeko',
                data_provider_variant_id = '0',
                gui = 'v3',
            ),
            'advanced': Variant(
                name = 'Advanced',
                data_provider=GamesmanOne,
                data_provider_game_id = 'teeko',
                data_provider_variant_id = '1',
                gui = 'v3',
            ),
        },
    gui = 'v3'),

    'tictactoe': Game(
        name='Tic-Tac-Toe',
        style=(GameStyle.DARTBOARD, GameStyle.PARTISAN),
        misc=(MiscTag.EDUCATIONAL,),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='ttt',
                data_provider_variant_id=3,
                gui='v3'),
            'misere': Variant(
                name='Misere',
                data_provider=GamesmanClassic,
                data_provider_game_id='ttt',
                data_provider_variant_id=1,
                gui='v3')
        },
        gui='v3'),

    'tictactwo': Game(
        name='Tic-Tac-Two',
        style=(GameStyle.DARTBOARD, GameStyle.REARRANGER, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='tttwo',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'),

    'tiltago': Game(
        name='Tiltago',
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='tiltago',
                data_provider_variant_id="regular",
                gui='v3')
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'toadsandfrogspuzzle': Game(
        name='Toads and Frogs Puzzle',
        misc=(MiscTag.EDUCATIONAL,),
        variants={
            str(v): Variant(
                name=f'{v >> 1} Frogs, {v >> 1} Toads',
                data_provider=GamesmanPuzzles,
                data_provider_game_id='toadsandfrogspuzzle',
                data_provider_variant_id=str(v),
                gui='v3'
            ) for v in (4, 6, 8, 10)
        },
        is_two_player_game=False,
        gui='v3'
    ),

    'tootandotto': Game(
        name='Toot and Otto',
        style=(GameStyle.DARTBOARD, GameStyle.PARTISAN),
        variants={
            '4': TootAndOtto(4),
            '5': TootAndOtto(5),
            '6': TootAndOtto(6)
        },
        gui='v3'),

    'topitop': Game(
        name="Topitop",
        style=(GameStyle.MAJORITY_CONTROL, GameStyle.PARTISAN),
        variants={
            'regular':  Variant(
                name="Standard Topitop",
                data_provider=GamesmanClassic,
                data_provider_game_id='topitop',
                data_provider_variant_id=0,
                gui='v3'
            )
        },
        gui='v3'),

    'topspin': Game(
        name="Top Spin",
        variants= {
            "10_2": Variant(
                name="10 disks, size-2 knob",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='topspin',
                data_provider_variant_id="10_2",
                gui='v3'
            ),
            "12_3": Variant(
                name="12 disks, size-3 knob",
                data_provider=GamesmanPuzzles,
                data_provider_game_id='topspin',
                data_provider_variant_id="12_3",
                gui='v3'
            )
        },
       is_two_player_game=False,
        gui='v3'
    ),

    'tsoroyematatu': Game(
        name='Tsoro Yematatu',
        style=(GameStyle.DARTBOARD, GameStyle.IMPARTIAL),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='tsoroyematatu',
                data_provider_variant_id=0,
                gui='v3')
        },
        gui='v3'
    ),

    'winkers' : Game(
        name = 'Winkers' ,
        style=(GameStyle.MAJORITY_CONTROL, GameStyle.PARTISAN),
        variants={
            'simplified': Variant(
                name = "Win if you can't move",
                data_provider=GamesmanOne,
                data_provider_game_id = 'winkers',
                data_provider_variant_id = '0',
                gui = 'v3',
            ),
        },
    gui = 'v3'),

    'y': Game(
        name='Y',
        style=(GameStyle.CONNECTION, GameStyle.PARTISAN),
        variants={
            'dim4': Variant(
                name='Dimension 4',
                data_provider=GamesmanClassic,
                data_provider_game_id='gameofy',
                data_provider_variant_id=0,
                gui='v3'),
            'dim5': Variant(
                name='Dimension 5',
                data_provider=GamesmanClassic,
                data_provider_game_id='gameofy',
                data_provider_variant_id=1,
                gui='v3'),
            'dim4-misere': Variant(
                name='Dimension 4 Misère',
                data_provider=GamesmanClassic,
                data_provider_game_id='gameofy',
                data_provider_variant_id=4,
                gui='v3'),
            'dim5-misere': Variant(
                name='Dimension 5 Misère',
                data_provider=GamesmanClassic,
                data_provider_game_id='gameofy',
                data_provider_variant_id=5,
                gui='v3'),
        },
        gui='v3'),

    'yote': Game(
        name='Yoté',
        style=(GameStyle.BLOCKING, GameStyle.CHASING, GameStyle.PARTISAN),
        variants={
            '3x3': Variant(
                name='3x3',
                data_provider=GamesmanClassic,
                data_provider_game_id='yote',
                data_provider_variant_id=0,
                gui='v2'),
            '3x4': Variant(
                name='3x4',
                data_provider=GamesmanClassic,
                data_provider_game_id='yote',
                data_provider_variant_id=1,
                gui='v2'),
            '4x4': Variant(
                name='4x4',
                data_provider=GamesmanClassic,
                data_provider_game_id='yote',
                data_provider_variant_id=2,
                gui='v2'),
        },
        gui='v2'),

        '4squaretictactoe': Game(
        name='4-Square-Tic-Tac-Toe',
        style=(GameStyle.DARTBOARD, GameStyle.PARTISAN),
        variants={
            'regular': Variant(
                name='Regular',
                data_provider=GamesmanClassic,
                data_provider_game_id='ttt4',
                data_provider_variant_id=3,
                gui='v3'),
            'misere': Variant(
                name='Misere',
                data_provider=GamesmanClassic,
                data_provider_game_id='ttt4',
                data_provider_variant_id=1,
                gui='v3'),
            'diamond': Variant(
                name='Diamond',
                data_provider=GamesmanClassic,
                data_provider_game_id='ttt4',
                data_provider_variant_id=4,
                gui='v3'),
            'diamond_misere': Variant(
                name='Diamond Misere',
                data_provider=GamesmanClassic,
                data_provider_game_id='ttt4',
                data_provider_variant_id=2,
                gui='v3')
        },
        gui='v3')
}

validate_registry(games)
