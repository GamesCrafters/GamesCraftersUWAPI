"""
===== STEP 1 ===== 
Create a function that returns Image AutoGUI Data for your game, given a variant of that game.
Return None if there is no Image AutoGUI Data for the given variant.

get_<game>(variant_id) should return JSON of the following form:

    {
        "defaultTheme": <name of default theme>,
        "themes": {
            <name of theme1>: {
                "space": [<width>, <height>],
                "centers": [ [<x0>,<y0>], [<x1>, <y1>], [<x2>, <y2>], [<x3>, <y3>], ... ],
                "background": <optional, path to background image>,
                "foreground": <optional, path to foreground image>,
                "charImages": {
                    <char1>: {"image": <path to image corresponding to char1>, "scale": <image scale>},
                    <char2>: { ... }
                    ...
                },
                "circleButtonRadius": <optional, radius of all default circle move buttons>,
                "lineWidth": <optional, width of all line move buttons>,
                "arrowWidth": <optional, width of all arrow move buttons>,
                "entitiesOverArrows": <optional, Boolean, whether entities are drawn over arrows>,
                "textEntityFontSize": <optional, font size of all text entities>,
                "textButtonFontSize": <optional, font size of all text move buttons>,
                "sounds": <optional> {
                    <char1>: <string, path to sound file>,
                    <char2>:
                },
                "animationType": <optional, string, animation type>,
                "defaultAnimationWindow": [start, end] <optional>
            },
            <name of theme2>: {
                ...
            },
            ...
        },
        "ambience": <optional, path to sound file>,
    }

(Scroll all the way down for Step 2).

"""

def get_boop(variant_id):
    size = 4
    board = [[i % size + 0.5, size - i // size + 0.5] for i in range(size * size)]
    pieces = 3
    slot_xs = [2.0, 1.0, 3.0]
    p1_supply = [[x, 5.535] for x in slot_xs[:pieces]]
    p2_supply = [[x, 0.465] for x in slot_xs[:pieces]]
    kitten_buttons = [[x - 0.25, y] for x, y in board]
    cat_buttons = [[x + 0.25, y] for x, y in board]
    nudges = {(1, 0): (0, -0.3), (0, 1): (-0.3, 0), (1, 1): (-0.22, 0.22), (1, -1): (0.22, 0.22)}
    line_centers = []
    for y in range(size):
        for x in range(size):
            for dx, dy in ((1, 0), (0, 1), (1, 1), (1, -1)):
                if 0 <= x + 2 * dx < size and 0 <= y + 2 * dy < size:
                    mx, my = board[(y + dy) * size + x + dx]
                    line_centers.append([mx + nudges[(dx, dy)][0], my + nudges[(dx, dy)][1]])
    # Turn markers at the left end of each supply tray: player 1 (bottom), player 2 (top).
    turn_markers = [[0.35, 5.535], [0.35, 0.465]]

    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [4, 6],
                "centers": board + p1_supply + p2_supply + kitten_buttons + cat_buttons + line_centers + turn_markers,
                "background": "boop/boards.svg",
                "charImages": {
                    "k": {"image": "boop/kitteno.svg", "scale": 0.85},
                    "K": {"image": "boop/cato.svg", "scale": 0.85},
                    "l": {"image": "boop/kitteng.svg", "scale": 0.85},
                    "L": {"image": "boop/catg.svg", "scale": 0.85},
                    "a": {"image": "boop/kittent.svg", "scale": 0.5},
                    "b": {"image": "boop/catt.svg", "scale": 0.5},
                    "t": {"image": "boop/turn.svg", "scale": 0.4},
                    # Graduation choices: click a piece (g) or a line marker (h).
                    "g": {"image": "boop/catt.svg", "scale": 0.85},
                    "h": {"image": "boop/catt.svg", "scale": 0.4}
                },
                "arrowWidth": 0.06,
                "entitiesOverArrows": False,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }


def get_snakestale(variant_id):
    width, height = (5, 4) if variant_id == "lvl5" else (4, 4)

    return {
        "defaultTheme" : "lvl",
        "themes" : {
            "lvl": {
                "space": [width, height],
                "centers": [[0.5 + (i % width), 0.5 + (i // width)] for i in range(width*height)],
                "background": f"snakestale/{variant_id}.svg",
                "charImages": {
                    "O":{"image": "snakestale/Hole.svg", "scale": 1},
                    "k":{"image": "snakestale/Water.svg", "scale": 1},
                    "X":{"image": "snakestale/obs.svg", "scale": 1},

                    "v":{"image": "snakestale/PHDOWN.svg", "scale": 1},
                    "w":{"image": "snakestale/PHUP.svg", "scale": 1},
                    "i":{"image": "snakestale/PHLEFT.svg", "scale": 1},
                    "r":{"image": "snakestale/PHRIGHT.svg", "scale": 1},

                    "q":{"image": "snakestale/PBODYVER.svg", "scale": 1},
                    "p":{"image": "snakestale/PBODYHOR.svg", "scale": 1},

                    "b":{"image": "snakestale/PCURVERD.svg", "scale": 1},
                    "c":{"image": "snakestale/PCURVELD.svg", "scale": 1},
                    "d":{"image": "snakestale/PCURVERU.svg", "scale": 1},
                    "e":{"image": "snakestale/PCURVELU.svg", "scale": 1},

                    "T":{"image": "snakestale/PTAILD.svg", "scale": 1},
                    "J":{"image": "snakestale/PTAILU.svg", "scale": 1},
                    "K":{"image": "snakestale/PTAILL.svg", "scale": 1},
                    "N":{"image": "snakestale/PTAILR.svg", "scale": 1},

                    "A":{"image": "snakestale/LHUP.svg", "scale": 1},
                    "B":{"image": "snakestale/LHDOWN.svg", "scale": 1},
                    "D":{"image": "snakestale/LHRIGHT.svg", "scale": 1},
                    "C":{"image": "snakestale/LHLEFT.svg", "scale": 1},

                    "Q":{"image": "snakestale/LBODYVER.svg", "scale": 1},
                    "P":{"image": "snakestale/LBODYHOR.svg", "scale": 1},

                    "M":{"image": "snakestale/LCURVERD.svg", "scale": 1},
                    "n":{"image": "snakestale/LCURVEDL.svg", "scale": 1},
                    "H":{"image": "snakestale/LCURVEUR.svg", "scale": 1},
                    "V":{"image": "snakestale/LCURVELU.svg", "scale": 1},

                    "W":{"image": "snakestale/LTAILD.svg", "scale": 1},
                    "S":{"image": "snakestale/LTAILU.svg", "scale": 1},
                    "Y":{"image": "snakestale/LTAILL.svg", "scale": 1},
                    "Z":{"image": "snakestale/LTAILR.svg", "scale": 1},

                    "E":{"image": "snakestale/WHUP.svg", "scale": 1},
                    "F":{"image": "snakestale/WHDOWN.svg", "scale": 1},
                    "G":{"image": "snakestale/WHRIGHT.svg", "scale": 1},
                    "I":{"image": "snakestale/WHLEFT.svg", "scale": 1},

                    "x":{"image": "snakestale/WBODYVER.svg", "scale": 1},
                    "y":{"image": "snakestale/WBODYHOR.svg", "scale": 1},

                    "z":{"image": "snakestale/WCURVERD.svg", "scale": 1},
                    "f":{"image": "snakestale/WCURVELD.svg", "scale": 1},
                    "g":{"image": "snakestale/WCURVERU.svg", "scale": 1},
                    "u":{"image": "snakestale/WCURVELU.svg", "scale": 1},

                    "o":{"image": "snakestale/WTAILD.svg", "scale": 1},
                    "m":{"image": "snakestale/WTAILU.svg", "scale": 1},
                    "t":{"image": "snakestale/WTAILL.svg", "scale": 1},
                    "j":{"image": "snakestale/WTAILR.svg", "scale": 1},
                },
                "arrowWidth": 0.1,
                "entitiesOverArrows": False,
                "sounds": {"x": "animals/snake.mp3"},
                "animationType": "simpleSlides"
        }}}

def get_neutreeko(variant_id):
    board_height = int(variant_id[:len(variant_id) // 2])
    board_length = int(variant_id[len(variant_id) // 2 + 1:])
    
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [board_height, board_length],
                "centers": [[(i % board_height) + 0.5, (i // board_length) + 0.5] for i in range(board_height*board_length)],
                "background": f"neutreekosvgs/checkerboard_gray_5x5.svg",
                "charImages": {
                    "W": {"image": "neutreekosvgs/white_piece.svg", "scale": 1},
                    "B": {"image": "neutreekosvgs/black_piece.svg", "scale": 1}
                },
                "arrowWidth": 0.1,
                "entitiesOverArrows": True,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

    
def get_hexapawn(variant_id):
   width = (int(variant_id) % 4) + 3
   height = 3

   return {
       "defaultTheme": "regular",
       "themes": {
           "regular": {
               "space" : [8 * width, 24],
               "centers": [[(i % width) * 8 + 4, (i // width) * 8 + 4] for i in range(width * height)],
               "background": f"hexapawn/{width}.svg",
               "charImages": {
                   "W": {"image": "chess/wikipedia/P.svg", "scale": 7},
                   "B": {"image": "chess/wikipedia/pp.svg", "scale": 7},
               },
               "arrowWidth": 1,
               "sounds": {"x": "general/remove.mp3"},
               "animationType": "simpleSlides"
           }
       }
   }

def get_0to10by1or2(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [9, 11],
                "centers": [[4.5, 0.5 + i] for i in range(10, -1, -1)],
                "background": "0to10by1or2/grid.svg",
                "charImages": {
                    "x": {"image": "0to10by1or2/x.svg", "scale": "1"}
                },
                "arrowWidth": 0.1,
                "entitiesOverArrows": True,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_sevenpennies(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [960,960],
                "centers": [[739.289, 76.657],[877.283, 215.999],[876.166, 727.324],[739.289, 882.208],[228.001, 881.834],[86.283, 727.324],[85.148, 215.999],[228.001, 77.012]],
                "background": "sevenpennies/7pennies.svg",
                "charImages": {
                    "p": {"image": "sevenpennies/penny.svg", "scale": "150"}
                },
                "arrowWidth": 30,
                "entitiesOverArrows": True,
                "sounds": {"x": "general/slide.mp3",
                            "y": "general/place.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_1dchess(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [8, 1],
                "centers": [[0.5 + i, 0.5] for i in range(8)],
                "background": "1dchess/grid.svg",
                "charImages": {
                    "K": {"image": "chess/wikipedia/K.svg", "scale": 1},
                    "N": {"image": "chess/wikipedia/N.svg", "scale": 1},
                    "R": {"image": "chess/wikipedia/R.svg", "scale": 1},
                    "k": {"image": "chess/wikipedia/kk.svg", "scale": 1},
                    "n": {"image": "chess/wikipedia/nn.svg", "scale": 1},
                    "r": {"image": "chess/wikipedia/rr.svg", "scale": 1},
                },
                "arrowWidth": 0.1,
                "entitiesOverArrows": False,
                "sounds": {
                    "x": "general/slide.mp3",
                    "y": "general/slideThenRemove.mp3"
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_3spot(variant_id):
    char_images = {
        "R": {"image": "3spot/R.svg", "scale": 1.0},
        "W": {"image": "3spot/W.svg", "scale": 1.0},
        "B": {"image": "3spot/B.svg", "scale": 1.0},
        "h": {"image": "3spot/h.svg", "scale": 0.3},
        "v": {"image": "3spot/v.svg", "scale": 0.3},
    }
    char_images.update({f"{i}": {"image": f"general/{i}.svg", "scale": 2} for i in range(10)})
    centers = [
        [0.5, 0.5], [1.5, 0.5], [2.5, 0.5], [0.5, 1.5], [1.5, 1.5],
        [2.5, 1.5], [0.5, 2.5], [1.5, 2.5], [2.5, 2.5],
        [0.35, 3.5], [0.65, 3.5], [2.35, 3.5], [2.65, 3.5], [-99, -99],
        [1, 0.5], [2, 0.5], [0.5, 1], [1.5, 1], [2.5, 1], [1, 1.5],
        [2, 1.5], [0.5, 2], [1.5, 2], [2.5, 2], [1, 2.5], [2, 2.5]
    ]
    centers = [[x + 0.0125, y + 0.0125] for x, y in centers] # need to adjust b/c of stroke width
    return {
        "defaultTheme": "standard",
        "themes": {
            "standard": {
                "space": [3.025, 4],
                "centers": centers,
                "background": "3spot/grid.svg",
                "charImages": char_images,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_abrobad(variant_id):
    tile_centers = [[190, 80], [300, 80],
                [135, 175], [245, 175], [355, 175],
                [80, 270], [190, 270], [300, 270], [410, 270],
                [135, 365], [245, 365], [355, 365]]
    tile_centers += [[435, 50]]  # END GAME BUTTON

    char_images = {
        "X": {"image": "y/W.svg", "scale": 117}, 
        "O": {"image": "y/B.svg", "scale": 117},
        "E": {"image": "abrobad/propose.svg", "scale": 160},
        "t": {"image": "general/basichitbox.svg", "scale": 99} 
    }
    
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [500, 500],
                "centers": tile_centers,
                "background": "abrobad/board.svg",
                "charImages": char_images,
                "arrowWidth": 7,
                "sounds": {
                    "y": "general/slide.mp3",
                    "x": "general/place.mp3"
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_achi(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [100, 100],
                "centers": [[i % 3 * 40 + 10, i // 3 * 40 + 10] for i in range(9)],
                "background": "achi/board.svg",
                "charImages": {
                    "x": {"image": "general/blackpiece.svg", "scale": 15},
                    "o": {"image": "general/whitepiece.svg", "scale": 15}
                },
                "circleButtonRadius": 6.5,
                "arrowWidth": 4,
                "entitiesOverArrows": True,
                "sounds": {
                    "x": "general/place.mp3",
                    "y": "general/slide.mp3"
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_adugo(variant_id):
    def adugo_iadata(dim):
        return {
            "defaultTheme": "regular",
            "themes": {
                "regular": {
                    "space": [dim * 10, dim * 10],
                    "background": f"adugo/grid{dim}x{dim}.svg",
                    "centers": [[100, 100]] + [
                        [i % dim * 10 + 5, i // dim * 10 + 5] for i in range(dim * dim)
                    ],
                    "charImages": {
                        "B": {"image": "general/blackpiece.svg", "scale": 9},
                        "W": {"image": "general/whitepiece.svg", "scale": 9}
                    },
                    "animationType": "simpleSlides",
                    "defaultAnimationWindow": [1, 27]
                }
            }
        }

    if variant_id in ("3x3", "5x5"):
        return adugo_iadata(int(variant_id[0]))
    return None

def get_allqueenschess(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [5, 5],
                "centers": [[i % 5 + 0.5, i // 5 + 0.5] for i in range(25)],
                "background": "general/checkerboard_gray_5x5.svg",
                "charImages": {
                    "W": {"image": "chess/wikipedia/Q.svg", "scale": 1},
                    "B": {"image": "chess/wikipedia/qq.svg", "scale": 1}
                },
                "entitiesOverArrows": True,
                "arrowWidth": 0.06,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_baghchal(variant_id):
    char_images = {f"{i}": {"image": f"general/{i}.svg", "scale": 1.2} for i in range(10)}
    char_images["G"] = {"image": "baghchal/G.svg", "scale": 0.7}
    char_images["T"] = {"image": "baghchal/T.svg", "scale": 0.75}
    
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [5, 6],
                "centers": [[0.5 + (i % 5), 0.5 + (i // 5)] for i in range(25)] + [[3.75,5.2], [3.95,5.2], [3.75,5.55], [3.95,5.55]],
                "background": "baghchal/grid5Diag.svg",
                "charImages": char_images,
                "arrowWidth": 0.05,
                "entitiesOverArrows": True,
                "sounds": {
                    "g": "animals/goat.mp3",
                    "t": "animals/tiger.mp3"
                },
                "animationType": "simpleSlides",
                "defaultAnimationWindow": [0, 25]
            }
        }
    }

def get_beeline(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [240, 144],
                "centers": [
                    [30, 71.9], [60, 54.6], [90, 37,3], [120, 20],
                    [60, 89.2], [90, 71.9], [120, 54.6], [150, 37.3],
                    [90, 106.5], [120, 89.2], [150, 71.9], [180, 54.6],
                    [120, 123.8], [150, 106.5], [180, 89.2], [210, 71.9]
                ],
                "background": "beeline/board.svg",
                "charImages": {
                    "W": {"image": "beeline/W.svg", "scale": 34.5},
                    "B": {"image": "beeline/B.svg", "scale": 34.5}
                },
                "arrowWidth": 2,
                "entitiesOverArrows": True,
                "sounds": {"b": "animals/bee.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_bishoppuzzle(variant_id):
    rows = int(variant_id[0])
    cols = int(variant_id[2])
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [cols, rows],
                "centers": [[0.5 + i // rows, 0.5 + i % rows] for i in range(rows * cols)],
                "background": f"bishoppuzzle/{variant_id}.svg",
                "charImages": {
                    "X": {"image": "chess/wikipedia/B.svg", "scale": 1},
                    "O": {"image": "chess/wikipedia/bb.svg", "scale": 1},
                },
                "entitiesOverArrows": True,
                "arrowWidth": 0.1,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_bug(variant_id):
    return {
        "defaultTheme": "default",
        "themes": {
            "default": {
                "space": [868, 802],
                "centers": [
                    [261, 101], [434.2, 101], [607.4, 101],                           # row 1: 11 12 13
                    [174.4, 251], [347.6, 251], [520.8, 251], [694.0, 251],           # row 2: 21 22 23 24
                    [87.8, 401], [261.0, 401], [434.2, 401], [607.4, 401], [780.6, 401],  # row 3: 31 32 33 34 35
                    [174.4, 551], [347.6, 551], [520.8, 551], [694.0, 551],           # row 4: 41 42 43 44
                    [261.0, 701], [434.2, 701], [607.4, 701]                       # row 5: 51 52 53
                ],
            "background": "bug/board.svg",
            "charImages": {
                    "b": {"image": "bug/bhex.svg", "scale": 190},
                    "r": {"image": "bug/rhex.svg", "scale": 190},
                },
                "circleButtonRadius": 30,
                "entitiesOverArrows": True,
                "sounds": {
                },
                "animationType": "simpleSlides",
            }
        }
    }

def get_change(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [80, 80],
                "centers": [
                    [70, 26], [70, 44], [70, 62], [50, 17], [50, 35], [50, 53], [50, 71],
                    [30, 8], [30, 26], [30, 44], [30, 62], [10, 17], [10, 35], [10, 53]
                ],
                "background": "change/graph.svg",
                "charImages": {
                    "o": {"image": "general/redpiece.svg", "scale": 10},
                    "x": {"image": "general/bluepiece.svg", "scale": 10}
                },
                "arrowWidth": 1,
                "entitiesOverArrows": True,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_chess(variant_id):
    pieces = {
        "K": "K", "Q": "Q", "R": "R", "B": "B", "N": "N", 
        "P": "P", "k": "kk", "q": "qq", "r": "rr", 
        "b": "bb", "n": "nn", "p": "pp"
    }
    return {
        "defaultTheme": "Wikipedia",
        "themes": {
            t: {
                "space": [8, 8],
                "arrowWidth": 0.1,
                "background": f"chess/{l}/grid.svg",
                "centers": [[i % 8 + 0.5, i // 8 + 0.5] for i in range(64)],
                "charImages": {
                    p: {"image": f"chess/{l}/{pieces[p]}.svg", "scale": 1} for p in pieces
                },
                "sounds": {
                    "x": "general/slide.mp3",
                    "y": "general/slideThenRemove.mp3"
                },
                "animationType": "simpleSlides"
            } for t, l in (("Wikipedia", "wikipedia"), ("Lichess", "lichess"))
        }
    }

def get_chinesecheckers(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {    
                'space': [272, 165],
                'background': "chinesecheckers/board.svg",
                'arrowWidth': 2,
                'centers': [
                    [9.3, 82.8],[41.0, 64.5],[72.8, 46.2],[104.5, 27.8],[136.2, 9.6],
                    [41.0, 101.1],[72.8, 82.8],[104.5, 64.5],[136.2, 46.2],[167.9, 27.8],
                    [72.8, 119.4],[104.5, 101.1],[136.2, 82.8],[167.9, 64.5],[199.6, 46.2],
                    [104.5, 137.7],[136.2, 119.4],[167.9, 101.1],[199.6, 82.8],[231.3, 64.5],
                    [136.2, 156.0],[167.9, 137.7],[199.6, 119.4],[231.3, 101.1],[262.9, 82.8],
                ],
                'charImages': {
                    "B": {"image": "general/bluepiece.svg", "scale": 15},
                    "R": {"image": "general/redpiece.svg", "scale": 15}
                },              
                "entitiesOverArrows": True,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides" 
            }
        }
    }


def get_chinesechess(variant_id):
    pieces = {
        "K": "general_r", "A": "advisor_r", "R": "chariot_r", "B": "elephant_r", "N": "horse_r",
        "P": "soldier_r", "Q": "soldier_r", "C":"cannon_r", "k": "general_b", "a": "advisor_b",
        "r": "chariot_b", "b": "elephant_b", "n": "horse_b", "p": "soldier_b", "q": "soldier_b", 
        "c":"cannon_b"
    }
    
    theme = {
        "space": [9, 10],
        "centers": [[i % 9 + 0.5, i // 9 + 0.5] for i in range(90)],
        "background": "chinesechess/board.svg",
        "arrowWidth": 0.1,
        "sounds": {
            "x": "general/slide.mp3",
            "y": "general/slideThenRemove.mp3"
        },
        "animationType": "simpleSlides"
    }
    
    return {
        "defaultTheme": "regular",
        "themes": {
            t: {
                "charImages": {
                    p: {"image": f"chinesechess/{t}/{pieces[p]}.svg", "scale": 1} for p in pieces
                }
            } | theme for t in ("regular", "graphical")
        }
    }


def get_chipschallenge(variant_id):
    
    """
    Tiles for future reference: https://wiki.bitbusters.club/Tile
    """

    match variant_id:
        case "1":
            row_size = 15
            column_size = 14   
    
    board_size = [row_size*20, column_size*20]
    centers = [[17.75 + 15.5626*x, 7.75 + 15.5625*y] for y in range(0, column_size) for x in range(row_size)]
    
    
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": board_size,
                "centers": centers,
                "background": f"chipschallenge/board.svg",
                "charImages": {
                    "W" : {"image": f"chipschallenge/wall.svg", "scale": 15},
                    "." : {"image": f"chipschallenge/floor.svg", "scale": 15},
                    "c" : {"image": f"chipschallenge/computer_chip.svg", "scale": 15},
                    "P" : {"image": f"chipschallenge/exit.svg", "scale": 15},
                    "B" : {"image": f"chipschallenge/blue_lock.svg", "scale": 15},
                    "R" : {"image": f"chipschallenge/red_lock.svg", "scale": 15},
                    "y" : {"image": f"chipschallenge/yellow_key.svg", "scale": 15},
                    "p" : {"image": f"chipschallenge/ox.svg", "scale": 30},
                    "b" : {"image": f"chipschallenge/blue_key.svg", "scale": 15},
                    "r" : {"image": f"chipschallenge/red_key.svg", "scale": 15},
                    "g" : {"image": f"chipschallenge/green_key.svg", "scale": 15},
                    "G" : {"image": f"chipschallenge/green_lock.svg", "scale": 15},
                    "Y" : {"image": f"chipschallenge/yellow_lock.svg", "scale": 15},
                    "C" : {"image": f"chipschallenge/socket.svg", "scale": 12},
                },
                "arrowWidth": 0.5,
                "sounds": {"x": "general/slide.mp3"}
            }
        }
    }    


def get_chomp(variant_id):
    rows, cols = variant_id.split('x')
    rows, cols = int(rows), int(cols)
    return {
        "defaultTheme": "choco",
        "themes": {
            "choco": {
                "space": [cols, rows],
                "centers": [[i % cols + 0.5,rows - (i // cols) - 0.5] for i in range(rows * cols)],
                "charImages": {
                    "x" : {"image": "chomp/x.svg", "scale": 1.01},
                    "p" : {"image": "chomp/p.svg", "scale": 1.01},
                    "t" : {"image": "general/basichitbox.svg", "scale": 1}  
                },
                "sounds": {"x": "chomp/chomp.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_chopsticks(variant_id):
    ctrorig = [[25.5, 22.5], [28.5, 18.5], [27, 14.5], [24.5, 10.5]]
    ctrs = ctrorig + [[x, 100 - y] for x, y in ctrorig] + [[100 - x, 100 - y] for x, y in ctrorig] + \
        [[100 - x, y] for x, y in ctrorig] # finger centers (16)
    
    x, y = 42, 17
    ctrs += [[x, y], [x, 100 - y], [100 - x, 100 - y], [100 - x, y]] # Straight-line attack arrow endpoints (4)

    x,y = 39, 28
    ctrs += [[x, y], [x, 100 - y], [100 - x, 100 - y], [100 - x, y]] # Diagonal-line attack arrow endpoints (4)

    ctrs += [[x, 50] for x in [ # Transfer move button centers (18)
        5,12,19,26,33,8.5,15.5,22.5,29.5, 95,88,81,74,67,91.5,84.5,77.5,70.5]]

    char_images = {c : {"image": f"chopsticks/{c}.svg", "scale": 100} for c in '678901234'}

    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [100, 100],
                "centers": ctrs,
                "background": "chopsticks/knuckles.svg",
                "foreground": "chopsticks/foreground.svg",
                "charImages": char_images | {"f" : {"image": "chopsticks/finger.svg", "scale": 100}},
                "arrowWidth": 1,
                "sounds": {"x": "general/remove.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_chungtoi(variant_id):
    gridctrs = [[i % 3 + 0.5, i // 3 + 0.5] for i in range(9)]
    ctrs = gridctrs + [[-99, -99]]
    ctrs += [[x - 0.2, y] for x, y in gridctrs]
    ctrs += [[x + 0.2, y] for x, y in gridctrs]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [3, 3],
                "centers": ctrs,
                "background": "chungtoi/grid.svg",
                "charImages": {
                    "T": {"image": "chungtoi/T.svg", "scale": 1.28},
                    "X": {"image": "chungtoi/X.svg", "scale": 1.28},
                    "t": {"image": "chungtoi/tt.svg", "scale": 1.28},
                    "x": {"image": "chungtoi/xx.svg", "scale": 1.28},
                    "p": {"image": "chungtoi/p.svg", "scale": 0.4},
                    "q": {"image": "chungtoi/q.svg", "scale": 0.4},
                    "r": {"image": "chungtoi/rotate.svg", "scale": 1.2},
                },
                "arrowWidth": 0.04,
                "sounds": {
                    "x": "general/place.mp3",
                    "y": "general/remove.mp3",
                    "z": "general/slide.mp3"
                },
                "animationType": "simpleSlides",
                "defaultAnimationWindow": [0, 9]
            }
        }
    }

def get_breakthrough(variant_id):
    # variant_id is "3x5" (original boards) or "3x7_p2" (cols x rows, pawn
    # rows); the board picture depends only on cols x rows.
    size = variant_id.split('_')[0]
    cols, rows = map(int, size.split('x'))
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [cols, rows],
                "centers": [[0.5 + i % cols, rows - 0.5 - i // cols] for i in range(rows * cols)],  # o (first to move) on row 0, drawn at the bottom
                "background": f"breakthrough/{size}.svg",
                "charImages": {
                    "x": {"image": "breakthrough/o.svg", "scale": 1},  # x is drawn blue (top)
                    "o": {"image": "breakthrough/x.svg", "scale": 1},  # o is drawn yellow (bottom, starts)
                },
                "arrowWidth": 0.1,
                "sounds": {
                    "x": "general/slide.mp3",
                },
                "animationType": "simpleSlides",
            }
        }
    }

def get_clobber(variant_id):
    def get_theme(cols, rows):
        return {
            "defaultTheme": "regular",
            "themes": {
                "regular": {
                    "space": [cols, rows],
                    "centers": [[0.5 + i % cols, 0.5 + i // cols] for i in range(rows * cols)],
                    "background": f"clobber/{variant_id}.svg",
                    "charImages": {
                        "x": {"image": "general/blackpiece.svg", "scale": 1},
                        "o": {"image": "general/whitepiece.svg", "scale": 1},
                    },
                    "arrowWidth": 0.1,
                    "sounds": {
                        "x": "general/slide.mp3",
                    },
                    "animationType": "simpleSlides",
                }
            }
        }
    match variant_id:
        case '3x4': return get_theme(3, 4)
        case '3x6': return get_theme(3, 6)
        case '5x3': return get_theme(5, 3)
        case '5x4': return get_theme(5, 4)

def get_clusterfuss(variant_id):
    # Variant ids are '<rows>x<cols>', or '<rows>x<cols>-misere' for the misere
    # variant, which plays on the same board and so uses the same SVG.
    # Centers are the cells in row-major order
    # from the top-left, matching GamesmanPy clusterfuss.py, listed twice: the
    # position string has a second layer of rows * cols characters where 's'
    # rings the checker selected by the first click of a two-click capture.
    # Keeping the ring in its own layer leaves the checker's own character
    # unchanged, so simpleSlides still slides it on the capture. The last
    # center is the pass-turn button (as in Othello) in a 0.7-high strip below
    # the board, for a player with no legal move.
    # Player 1 (x, Blue in GamesmanPy) moves first.
    size = variant_id.removesuffix('-misere')
    rows, cols = map(int, size.split('x'))
    cells = [[0.5 + i % cols, 0.5 + i // cols] for i in range(rows * cols)]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [cols, rows + 0.7],
                "centers": cells + cells + [[cols / 2, rows + 0.35]],
                "background": f"clusterfuss/{size}.svg",
                "charImages": {
                    "x": {"image": "general/bluepiece.svg", "scale": 0.8},
                    "o": {"image": "general/redpiece.svg", "scale": 0.8},
                    "s": {"image": "clusterfuss/selected.svg", "scale": 0.8},
                    "P": {"image": "othello/P.svg", "scale": 0.6},
                },
                "circleButtonRadius": 0.15,
                "arrowWidth": 0.1,
                "sounds": {
                    "x": "general/slideThenRemove.mp3",
                },
                "animationType": "simpleSlides",
            }
        }
    }

def get_clock_solitaire(variant_id):
    scale = 1
    arrowWidth = 0.15
    ctrs = [[5, 1.34], [6.99, 1.83], [8.33, 3.23], [8.86, 5], [8.33, 6.87], [6.99, 8.3], [5, 8.66], [2.93, 8.29], [1.64, 6.87], [1.14, 5], [1.64, 3.24], [2.93, 1.83], [5.93, 3.44], [6.93, 5], [5.93, 6.68], [3.92, 6.68], [3.13, 5], [3.92, 3.44], [5, 5]]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [10, 10],
                "centers": ctrs,
                "background": f"clocksolitaire/{variant_id}_grid.svg",
                'charImages': {"x": {'image': 'general/brownpiece.svg', 'scale': scale}},
                'arrowWidth': arrowWidth,
                'sounds': {'x': 'general/slideThenRemove.mp3'},
                'animationType': 'entityFade'
            },
        },
    }

def get_connect4(variant_id):
    def get_theme(cols):
        centers = [[0.5 + i // 6, 1.5 + i % 6] for i in range(cols * 6)]
        return {
            "defaultTheme": "normal",
            "themes": {
                "normal": {
                    "space": [cols, 7],
                    "centers": centers + [[i % cols + 0.5, i // cols] for i in range(cols * 2)],
                    "foreground": f"connect4/foreground6x{cols}.svg",
                    "charImages": {
                        "X": {"image": "general/blue_circle.svg", "scale": 1},
                        "O": {"image": "general/red_circle.svg", "scale": 1},
                    },
                    "arrowWidth": 0.13,
                    "sounds": {"x": "general/remove.mp3"},
                    "animationType": "entityFade"
                }
            }
        }
    if variant_id == "6x6":
        return get_theme(6)
    elif variant_id == "6x7":
        return get_theme(7)
    return None

def get_connect4twist(variant_id):
    def get_theme(cols):
        if cols == 4:
            offset = 0.8
            y_offset = 1.2
            scale = 0.8
            piece_scale = 0.85
        else:
            offset = 0.4
            y_offset = 1.3
            scale = 0.775
            piece_scale = 0.75
        centers = [[offset + (i % cols) * scale, y_offset + (i // cols) * scale] for i in range(cols * 4)]
        return {
            "defaultTheme": "normal",
            "themes": {
                "normal": {
                    "space": [4, cols],
                    "centers": centers + [[offset + (i % cols) * scale, (i // cols) * scale] for i in range(cols * 2)],
                    "foreground": f"connect4twist/foreground4x{cols}.svg",
                    "charImages": {
                        "x": {"image": "general/blue_circle.svg", "scale": piece_scale},
                        "o": {"image": "general/red_circle.svg", "scale": piece_scale},
                        "l": {"image": "connect4twist/left.svg", "scale": 0.5},
                        "r": {"image": "connect4twist/right.svg", "scale": 0.5}
                    },
                    "arrowWidth": 0.13,
                    "sounds": {"x": "general/remove.mp3"},
                    "animationType": "entityFade"
                }
            }
        }
    if variant_id == "4x4":
        return get_theme(4)
    elif variant_id == "4x5":
        return get_theme(5)
    return None

def get_dao(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [4, 4],
                "centers": [[i % 4 + 0.5, i // 4 + 0.5] for i in range(16)],
                "background": "dao/grid.svg",
                "charImages": {
                    "O": {"image": "dao/W.svg", "scale": 0.9},
                    "X": {"image": "dao/B.svg", "scale": 0.9}
                },
                "arrowWidth": 0.1,
                "entitiesOverArrows": True,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_dawsonschess(variant_id):
    size = int(variant_id)
    char_images = {"t": {"image": "general/basichitbox.svg", "scale": 44}} | {
        e: {"image": f"dawsonschess/{e}.svg", "scale": 45} for e in 'bx'}
    return {
        "defaultTheme": "kings",
        "themes": {
            "kings": {
                "space": [45 + (size - 1) * 44, 45],
                "centers": [[22.5 + i * 44, 22.5] for i in range(size)],
                "charImages": char_images,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_dinododgem(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [6, 6],
                "centers": [[i // 5 + 0.5, 5.5 - (i % 5)] for i in range(25)] +[
                    [1.5, 0.5], [2.5, 0.5], [3.5, 0.5], [4.5, 0.5], 
                    [5.5, 1.5], [5.5, 2.5], [5.5, 3.5], [5.5, 4.5]
                ],
                "background": "dinododgem/grid.svg",
                "charImages": {
                    "o": {"image": "dinododgem/purple.svg", "scale": 0.9},
                    "x": {"image": "dinododgem/triceratops.svg", "scale": 0.9}
                },
                "arrowWidth": 0.09,
                "entitiesOverArrows": True,
                "sounds": {
                    "x": "animals/tiger.mp3",
                    "y": "animals/dragon.mp3"  
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_dodgem(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [4, 4],
                "centers": [[i % 4 + 0.5, i // 4 + 0.5] for i in range(16)],
                "background": "dodgem/grid.svg",
                "charImages": {
                    "o": {"image": "general/bluepiece.svg", "scale": 1}, 
                    "x": {"image": "general/redpiece.svg", "scale": 1}
                },
                "entitiesOverArrows": True,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_domineering(variant_id):
    scale, p = 1, 1
    sL = int(variant_id) # sideLength

    if sL == 4:
        scale, p = 24.625, 13.0625
    elif sL == 5:
        scale, p = 19.76, 10.48
    else:
        scale, p = 16.5, 8.75
    
    q = p + scale / 2
    centers = [[i % sL * scale + p, i // sL * scale + p] for i in range(sL * sL)]
    centers += [[i % (sL - 1) * scale + q, i // (sL - 1) * scale +p] for i in range(sL * (sL - 1))]
    centers += [[i % sL * scale + p, i // sL * scale + q] for i in range(sL * (sL - 1))]

    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [100, 100],
                "centers": centers,
                "background": f"domineering/{variant_id}.svg",
                "charImages": {
                    "u": {"image": "domineering/u.svg", "scale": scale * 1.1},
                    "d": {"image": "domineering/d.svg", "scale": scale * 1.1},
                    "l": {"image": "domineering/l.svg", "scale": scale * 1.1},
                    "r": {"image": "domineering/r.svg", "scale": scale * 1.1},
                    "h": {"image": "3spot/h.svg", "scale": scale / 2.5}, 
                    "v": {"image": "3spot/v.svg", "scale": scale / 2.5}, 
                },
                "sounds": {"x": "general/remove.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_dragonsandswans(variant_id):
    char_images = {
        "x": {"image": "swans/D.svg", "scale": 8}, 
        "o": {"image": "swans/o.svg", "scale": 6},
        "s": {"image": "swans/s.svg", "scale": 6}
    }
    char_images |= {c: {"image": f"general/{c}.svg", "scale": 8.8} for c in '0123456789'}
    centers = [[i % 4 * 10 + 5, i // 4 * 10 + 5] for i in range(16)]
    centers += [[28.7, 43], [30.2, 43], [28.7, 46], [30.2, 46]]
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [40, 50],
                "centers": centers,
                "background": "swans/grid4.svg",
                "charImages": char_images,
                "entitiesOverArrows": True,
                "sounds": {
                    "x": "animals/dragon.mp3",
                    "o": "animals/swan.mp3"
                },
                "animationType": "simpleSlides",
                "defaultAnimationWindow": [0, 16]
            }
        }
    }

def get_dshogi(variant_id):
    board = [[100 + x * 100, 100 + y * 100] for y in range(4) for x in range(3)]
    forest_captured = [[425, 450], [550, 450], [485, 325]]
    sky_captured = [[550, 51], [425, 51], [485, 175]]
    giraffe_placement = [[100 + x * 100, 75 + y * 100] for y in range(4) for x in range(3)]
    elephant_placement = [[75 + x * 100, 125 + y * 100] for y in range(4) for x in range(3)]
    chick_placement = [[125 + x * 100, 125 + y * 100] for y in range(4) for x in range(3)]
    centers = board + forest_captured + sky_captured + giraffe_placement + \
              elephant_placement + chick_placement
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [601, 501],
                "centers": centers,
                "background": "dshogi/background.svg",
                "charImages": {
                    "a": {"image": "dshogi/sky_elephant_2.svg", "scale": 100},
                    "A": {"image": "dshogi/forest_elephant_2.svg", "scale": 100},
                    "b": {"image": "dshogi/sky_giraffe_2.svg", "scale": 100},
                    "B": {"image": "dshogi/forest_giraffe_2.svg", "scale": 100},
                    "c": {"image": "dshogi/sky_chick.svg", "scale": 100},
                    "C": {"image": "dshogi/forest_chick.svg", "scale": 100},
                    "d": {"image": "dshogi/sky_chick_2.svg", "scale": 100},
                    "D": {"image": "dshogi/forest_chick_2.svg", "scale": 100},
                    "e": {"image": "dshogi/sky_elephant.svg", "scale": 100},
                    "E": {"image": "dshogi/forest_elephant.svg", "scale": 100},
                    "g": {"image": "dshogi/sky_giraffe.svg", "scale": 100},
                    "G": {"image": "dshogi/forest_giraffe.svg", "scale": 100},
                    "h": {"image": "dshogi/sky_hen.svg", "scale": 100},
                    "H": {"image": "dshogi/forest_hen.svg", "scale": 100},
                    "l": {"image": "dshogi/sky_lion.svg", "scale": 100},
                    "L": {"image": "dshogi/forest_lion.svg", "scale": 100},
                    "0": {"image": "dshogi/giraffe_move_token.svg", "scale": 50},
                    "1": {"image": "dshogi/elephant_move_token.svg", "scale": 50},
                    "2": {"image": "dshogi/chick_move_token.svg", "scale": 50},
                },
                "arrowWidth": 2,
                "sounds": {
                    "x": "general/slide.mp3",
                    "y": "general/place.mp3"
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_euclidsgame(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [10, 10],
                "background": "euclidsgame/grid.svg",
                "centers": [[i % 10 + 0.5, i // 10 + 0.5] for i in range(100)],
                "charImages": {
                    "X": {"image": "euclidsgame/cut.svg", "scale": 0.9},
                    "h": {"image": "euclidsgame/h.svg", "scale": 1}
                },
                "sounds": {"x": "general/remove.mp3"},
                "animationType": "entityFade",
                "defaultAnimationWindow": [0, 100]
            }
        }
    }

def get_expantix(variant_id):
    rows = int(variant_id)
    cols = int(variant_id)
    boardsize = rows * cols
    center_references = [[i % cols + 1.5, rows - 1 - i // cols + 0.5] for i in range(boardsize)] + [[i + 1.5, rows + 0.5] for i in range(cols)] + [[0.5, i + 0.5] for i in range(rows + 1)]
    centers = []
    for x, y in [[0, 0], [0.32, -0.1], [0.32, 0.1], [-0.1, -0.32], [0.1, -0.32], [-0.32, -0.1], [-0.32, 0.1], [-0.1, 0.32], [0.1, 0.32]]:
        centers.extend([[col + x, row + y] for col, row in center_references])
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [rows + 1, cols + 1],
                "centers": centers,
                "background": f"expantix/grid{rows}.svg",
                "charImages": {
                    "X": {"image": "general/blackpiece.svg", "scale": 1},
                    "r": {"image": "expantix/right.svg", "scale": 0.2},
                    "R": {"image": "expantix/rightt.svg", "scale": 0.2},
                    "u": {"image": "expantix/up.svg", "scale": 0.2},
                    "U": {"image": "expantix/upp.svg", "scale": 0.2},
                    "l": {"image": "expantix/left.svg", "scale": 0.2},
                    "L": {"image": "expantix/leftt.svg", "scale": 0.2},
                    "d": {"image": "expantix/down.svg", "scale": 0.2},
                    "D": {"image": "expantix/downn.svg", "scale": 0.2},
                },
                "circleButtonRadius": 0.125,
                "sounds": {"x": "general/place.mp3"},
            }
        }
    }

def get_fivefieldkono(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [200, 200],
                "centers": [[i % 5 * 40 + 20, i // 5 * 40 + 20] for i in range(25)],
                "background": "fivefieldkono/board.svg",
                "charImages": {
                    "x": {"image": "general/whitepiece.svg", "scale": 25},
                    "o": {"image": "general/blackpiece.svg", "scale": 25}
                },
                "arrowWidth": 5,
                "entitiesOverArrows": True,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_fjords(variant_id):
    # 5x5 triangular grid: even rows are shifted right by half a cell and
    # rows are sqrt(3)/2 apart, so every edge is one unit long.
    row_height = 0.8660254
    vertex_centers = [
        [i % 5 + 0.5 + (0.5 if (i // 5) % 2 == 0 else 0), 0.5 + (i // 5) * row_height]
        for i in range(25)
    ]
    # Shaded stones for pieces and small dots for move buttons, so buttons
    # (filled with the flat turn color when hints are off) never look like pieces.
    char_images = {
        "B": {"image": "general/bluepiece.svg", "scale": 0.8},
        "R": {"image": "general/redpiece.svg", "scale": 0.8},
    }

    if variant_id == "regular":
        centers = vertex_centers
        background = "fjords/regular.svg"
    else:
        # Random boards draw edges and empty vertices from the position
        # string: one center per possible grid edge (its midpoint), then the
        # 25 vertices. Edge order must match Fjords._grid_edge_slots in
        # GamesmanPy: every grid edge (i, j) with i < j, sorted.
        edges = []
        for i in range(25):
            row, col = divmod(i, 5)
            down_diagonal = col + 1 if row % 2 == 0 else col - 1
            for ncol, nrow in [(col + 1, row), (col, row + 1), (down_diagonal, row + 1)]:
                if 0 <= ncol < 5 and nrow < 5:
                    edges.append((i, nrow * 5 + ncol))
        edge_centers = [
            [(vertex_centers[i][0] + vertex_centers[j][0]) / 2, (vertex_centers[i][1] + vertex_centers[j][1]) / 2]
            for i, j in sorted(edges)
        ]
        centers = edge_centers + vertex_centers
        background = "fjords/blank.svg"
        char_images = {
            **char_images,
            "o": {"image": "fjords/vertex.svg", "scale": 1},
            "h": {"image": "fjords/edge_h.svg", "scale": 1},
            "r": {"image": "fjords/edge_r.svg", "scale": 1},
            "l": {"image": "fjords/edge_l.svg", "scale": 1},
        }

    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [5.5, 1 + 4 * row_height],
                "centers": centers,
                "background": background,
                "charImages": char_images,
                "circleButtonRadius": 0.13,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade",
            }
        }
    }

def get_flowfree(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [5, 5],
                "centers": [[0.5 + i % 5, 0.5 + i // 5] for i in range(25)],
                "background": "flowfree/grid.svg",
                "charImages": {
                    "1": {"image": "general/teal_circle.svg",   "scale": 0.8},
                    "2": {"image": "general/orange_circle.svg", "scale": 0.8},
                    "3": {"image": "general/purple_circle.svg", "scale": 0.8},
                    "4": {"image": "general/pink_circle.svg",   "scale": 0.8},
                    "5": {"image": "general/brown_circle.svg",  "scale": 0.8},
                },
                "arrowWidth": 0.15,
                "entitiesOverArrows": False,
                "arrowClipSource": True,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade",
            }
        }
    }

def get_fourfieldkono(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [4, 4],
                "centers": [[i % 4 + 0.5, i // 4 + 0.5] for i in range(16)],
                "background": "fourfieldkono/4fk.svg",
                "charImages": {
                    "x": {"image": "general/whitepiece.svg", "scale": 0.9},
                    "o": {"image": "general/blackpiece.svg", "scale": 0.9}
                },
                "arrowWidth": 0.08,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_forestfox(variant_id):
    pieces = {
        "a": "bell1", "b": "bell2", "c": "bell3", "d": "bell4", "e": "bell5", "f": "key1",
        "g": "key2", "h":"key3", "i": "key4", "j": "key5", "k": "moon1", "l": "moon2",
        "m": "moon3", "n": "moon4", "o": "moon5"
    }
    nums = {str(n): {"image": f"general/{n}.svg", "scale": 450} for n in range(8)}
    char_images = {p: {"image": f"forestfox/{pieces[p]}.svg", "scale": 200} for p in pieces}
    char_images = char_images | {"z": {"image": "forestfox/button.svg", "scale": 350}}
    handcenters = [[i % 7 * 150 + 125, i // 7 * 600 + 150] for i in range(14)]
    centers = handcenters + [[575, 450], [200, 450], [950, 450], [425, 450], [725, 450]]
    centers += [[x, y + 80] for x, y in handcenters]
    # decree card, first card, second card, 1st score, 2nd score
        
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [1150, 900],
                "centers": centers,
                "background": "forestfox/cardboard.svg",
                "charImages": nums | char_images,
                "circleButtonRadius": 16,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_foxandhounds(variant_id):
    return {
        "defaultTheme": "lichess",
        "themes": {
            "lichess": {
                "space": [8, 8],
                "centers": [
                    [i % 8 + 0.5, i // 8 + 0.5] for i in 
                    (1, 3, 5, 7, 8, 10, 12, 14, 17, 19, 21, 23, 24, 26, 28, 30,
                     33, 35, 37, 39, 40, 42, 44, 46, 49, 51, 53, 55, 56, 58, 60, 62)
                ],
                "background": "chess/lichess/grid.svg",
                "charImages": {
                    "F": {"image": "foxandhounds/F.svg", "scale": 1},
                    "G": {"image": "foxandhounds/G.svg", "scale": 1},
                },
                "arrowWidth": 0.1,
                "entitiesOverArrows": True,
                "sounds": {
                    "f": "animals/fox.mp3",
                    "h": "animals/dog.mp3"
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_ghost(variant_id):
    centers = [[12.5, 2.63]]
    centers += [[i % 7 * 2.5 + 5, i // 7 * 2.5 + 8.5] for i in range(21)] # First 21 letter buttons
    centers += [[7.5 + 2.5 * i, 16] for i in range(5)] # Last 5 letter buttons
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [25, 25],
                "background": "ghost/gray_background.svg",
                "centers": centers,
                "charImages": {}, # We only use text entities and move buttons.
                "textEntityFontSize": 1.2,
                "sounds": {"x": "general/remove.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_gobblet_gobblers(variant_id):
    faces = [[4 + 10 * i, 5 + 10 * j] for j in range(3) for i in range(3)]
    small_board = [[8.5 + 10 * i, 7.5 + 10 * j] for j in range(3) for i in range(3)]
    medium_board = [[8.5 + 10 * i, 5 + 10 * j] for j in range(3) for i in range(3)]
    large_board = [[8.5 + 10 * i, 2.5 + 10 * j] for j in range(3) for i in range(3)]
    remaining_pieces = [[2, 35], [5, 34], [11, 33], [17, 35], [21, 34], [27, 33],
                        [2, 42], [5, 41], [11, 40], [17, 42], [21, 41], [27, 40]]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [30, 45],
                "centers": faces + small_board + medium_board + large_board + remaining_pieces,
                "background": "gobblet/3x3grid_tall.svg",
                "charImages": {
                    "O": {"image": "ttt/o.svg", "scale": 2},
                    "P": {"image": "ttt/o.svg", "scale": 4.5},
                    "Q": {"image": "ttt/o.svg", "scale": 7.5},
                    "X": {"image": "ttt/x.svg", "scale": 2},
                    "Y": {"image": "ttt/x.svg", "scale": 4.5},
                    "Z": {"image": "ttt/x.svg", "scale": 7.5}
                },
                "arrowWidth": 0.4,
                "entitiesOverArrows": True,
                "circleButtonRadius": 0.8,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_graphgame(variant_id):
    centers, space, arrowWidth, scale, img = None, None, None, None, None
    if variant_id == "0":
        centers = [[50, 94.588], [59, 79], [41, 79], [59, 61], [41, 61], [59, 43], [41, 43], 
          [59, 25], [41, 25], [59, 7], [41, 7]]
        space = [100, 100]
        arrowWidth = 0.8
        scale = 5
        img = 'P'
    elif variant_id == "1":
        centers = [[70,5], [83,5], [83,15], [70,15], [83,25], [70,25], [70,35],[83,35],
                [70,45],[83,45],[70,55],[83,55], [50,65], [40, 65], [60,55], [40, 55],
                [20,75], [40,75], [25,85], [8,55], [23,55]]
        space = [90, 90]
        arrowWidth = 0.5
        scale = 4
        img = 'pp'
    else:
        space = [100, 100]
        centers = [[41,14],[32,31],[50,31],[14,50],[32,50],[68,50],[86,50],[14,68],[32,68],
                   [50,68],[68,68],[86,68],[14,86],[32,86],[50,86],[68,86]]
        arrowWidth = 0.8
        scale = 5
        img = 'P'
    
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": space,
                "background": f"graphgame/graph{variant_id}.svg",
                "centers": centers,
                "charImages": {
                    "x": {"image": f"chess/wikipedia/{img}.svg", "scale": scale}
                },
                "arrowWidth": arrowWidth,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_towersofhanoi(variant_id):
    num_poles = int(variant_id[0])
    num_disks = int(variant_id[-1])
    width = (num_poles * 4) * (num_disks + 2)
    x_offset, x_step = width // (num_poles * 2), width // num_poles
    y_offset, y_step = 4 + width // 2, 4

    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [width, width],
                "centers": [
                    [x_offset + x * x_step, y_offset + y * y_step] 
                    for y in range(num_disks) for x in range(num_poles)],
                "background": f"towersofhanoi/z{num_poles}_{num_disks}.svg",
                "charImages": {
                    c: {"image": f"towersofhanoi/{c}.svg", "scale": 40} for c in 'ABCDEFGH'
                },
                "arrowWidth": 1,
                "sounds": {"x": "general/slideThenRemove.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_hadron(variant_id):
    # 'regular' is the standard 5x5 board (GamesmanClassic option 5). The
    # themes also support a '3x3' variant (GamesmanClassic option 1), which can
    # be registered in games/__init__.py once the server has its database.
    n = 3 if variant_id == "3x3" else 5
    centers = [[i % n + 0.5, n - 1 - i // n + 0.5] for i in range(n * n)]

    # All Hadron themes use only standard Image AutoGUI fields; their effects
    # live in the SVG and sound files:
    # - Each piece SVG carries its own CSS landing animation, which plays when
    #   GamesmanUni draws a newly placed piece. That is why these themes set no
    #   animationType: a fade would draw the piece twice.
    # - Hadron's move buttons use the token "-" (A_-_<cell>_<sound>), so the
    #   "-" image is the Move Value dot. It is drawn as GamesmanUni's
    #   MoveButtonSVG, which colours it by move value and shades it by
    #   remoteness. A transparent square in the dot SVG makes the whole cell
    #   clickable. "-" never appears in a position string, so it is never drawn
    #   as a piece.
    # - Sounds are keyed by the colour that moved (the last character of the
    #   move string).

    # Sculpted Clay: volumetric clay pieces on a green clay "grass" board. A
    # placed piece falls, its base squashes first and its top a beat later,
    # then both recover. Blue = aqua from Clay's logo; Red = orange-red. Pieces
    # are 1.08 cells wide and stay inside their cells while landing. Move Value
    # dots are large and full colour on a white disc.
    sculpted_clay = {
        "space": [n, n],
        "centers": centers,
        "background": f"hadron/clay/board{n}-grass.svg",
        "charImages": {
            "r": {"image": "hadron/clay/red.svg", "scale": 1.08},
            "b": {"image": "hadron/clay/blue.svg", "scale": 1.08},
            "-": {"image": "hadron/clay/dot.svg", "scale": 1}
        },
        # Red = liquid bubble, Blue = funny slide (Mixkit). Each file starts
        # with a short silence so the sound begins when the clay touches the
        # board.
        "sounds": {
            "r": "hadron/red-mixkit-liquid-bubble-3000-contact.wav",
            "b": "hadron/blue-mixkit-funny-video-game-slide-2888-contact.wav"
        }
    }

    # Pebble · Coral & Cobalt: matte soft-clay tiles with a soft landing.
    pebble = {
        "space": [n, n],
        "centers": centers,
        "background": f"hadron/pebble/board{n}.svg",
        "charImages": {
            "r": {"image": "hadron/pebble/coral-cobalt-red.svg", "scale": 1},
            "b": {"image": "hadron/pebble/coral-cobalt-blue.svg", "scale": 1},
            "-": {"image": "hadron/pebble/dot.svg", "scale": 1}
        },
        "sounds": {"r": "ttt/X.mp3", "b": "ttt/O.mp3"}
    }

    # Living Glass: a translucent board with recessed cells and domed tiles
    # that settle with a light spring. Sounds are the reverse of Sculpted
    # Clay: Blue = liquid bubble, Red = funny slide.
    living_glass = {
        "space": [n, n],
        "centers": centers,
        "background": f"hadron/glass/board{n}.svg",
        "charImages": {
            "r": {"image": "hadron/glass/red.svg", "scale": 1},
            "b": {"image": "hadron/glass/blue.svg", "scale": 1},
            "-": {"image": "hadron/glass/dot.svg", "scale": 1}
        },
        "sounds": {
            "b": "hadron/red-mixkit-liquid-bubble-3000-contact.wav",
            "r": "hadron/blue-mixkit-funny-video-game-slide-2888-contact.wav"
        }
    }

    return {
        "defaultTheme": "Sculpted Clay",
        "themes": {
            "Sculpted Clay": sculpted_clay,
            "Pebble · Coral & Cobalt": pebble,
            "Living Glass": living_glass,
            "regular": {
                "space": [n, n],
                # Character i of the position string is cell i, A1 to E5 row
                # by row; row 1 is drawn at the bottom, as in the text interface.
                "centers": [[i % n + 0.5, n - 1 - i // n + 0.5] for i in range(n * n)],
                "background": f"hadron/{n}x{n}grid.svg",
                # A placed tile colours its whole cell. The grid is drawn
                # again over the tiles so the lines stay visible.
                "charImages": {
                    "r": {"image": "hadron/red.svg", "scale": 1.01},
                    "b": {"image": "hadron/blue.svg", "scale": 1.01}
                },
                "foreground": f"hadron/{n}x{n}grid.svg",
                "circleButtonRadius": 0.22,
                # one placement sound per player, as in Tic-Tac-Toe
                "sounds": {"r": "ttt/X.mp3", "b": "ttt/O.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_hareandhounds(variant_id):
    def hareandhounds_iadata(name, width, num_width):
        main_centers = [[40 * i + 50, 40 * j + 10] for i in range(num_width) for j in range(3)]
        return {
            "defaultTheme": "regular",
            "themes": {
                "regular": {
                    "space": [width, 100],
                    "centers": [[10, 50]] + main_centers + [[width - 10, 50]],
                    "background": f"hareandhounds/board{name}.svg",
                    "charImages": {
                        "d": {"image": "hareandhounds/d.svg", "scale": 20},
                        "r": {"image": "hareandhounds/r.svg", "scale": 20}
                    },
                    "arrowWidth": 2,
                    "entitiesOverArrows": True,
                    "sounds": {
                        "r": "animals/bunny.mp3",
                        "d": "animals/dog.mp3"
                    },
                    "animationType": "simpleSlides"
                }
            }
        }

    if variant_id == "s-hounds-first" or variant_id == "s-hare-first":
        return hareandhounds_iadata('small', 180, 3)
    elif variant_id == "m-hounds-first" or variant_id == "m-hare-first":
        return hareandhounds_iadata('medium', 260, 5)
    elif variant_id == "l-hounds-first" or variant_id == "l-hare-first":
        return hareandhounds_iadata('large', 340, 7)
    return None

def get_hashi(variant_id):
    match variant_id:
        case "4x4":
            max_x, max_y = 3, 3
        case "6x6_lvl1" | "6x6_lvl2" | "6x6_lvl3" | "6x6_lvl4":
            max_x, max_y = 5, 5

    width = (max_x * 2) + 1
    height = (max_y * 2) + 1

    space = [width + 3, height + 3]
    centers = [[x + 1.5, y + 1.5] for y in range(height) for x in range(width)]

    char_images = {
        "h": {"image": "hashi/horiz1.svg", "scale": 1},
        "H": {"image": "hashi/horiz2.svg", "scale": 1},
        "v": {"image": "hashi/vert1.svg", "scale": 1},
        "V": {"image": "hashi/vert2.svg", "scale": 1},
        "q": {"image": "hashi/horizpill.svg", "scale": 2},
        "Q": {"image": "hashi/vertpill.svg", "scale": 2} 
    }
    
    for i in range(1, 9):
        char_images[str(i)] = {"image": f"hashi/node_default_{i}.svg", "scale": 1}

    satisfied_chars = ["a", "b", "c", "d", "e", "f", "g", "i"]
    for i in range(8):
        char = satisfied_chars[i]
        char_images[char] = {"image": f"hashi/node_satisfied_{i+1}.svg", "scale": 1}

    over_chars = ["A", "B", "C", "D", "E", "F", "G", "I"]
    for i in range(8):
        char = over_chars[i]
        char_images[char] = {"image": f"hashi/node_over_{i+1}.svg", "scale": 1}
    
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": space,
                "centers": centers,
                "animationType": "entityFade",
                "arrowWidth": 0.2,
                "charImages":char_images,
                "sounds": {
                    "x": "general/place.mp3"
                }
            }
        }
    }

def get_jan(variant_id):
    return {
        "defaultTheme": "default",
        "themes": {
            "default": {
                "space": [800, 800],
                "centers": [ [((i % 4) * 200) + 100, ((i // 4) * 200) + 100] for i in range(16)],
                "background": "jan/board.svg",
            "charImages": {
                    "b": {"image": "general/blackpiece.svg", "scale": 125},
                    "w": {"image": "general/whitepiece.svg", "scale": 125},
                },
                "circleButtonRadius": 6.5,
                "arrowWidth": 25,
                "entitiesOverArrows": True,
                "sounds": {
                    "s": "general/slide.mp3",
                },
                "animationType": "simpleSlides",
            }
        }
    }

def get_hobaggonu(variant_id):
    return {
        "defaultTheme": "simple",
        "themes": {
            "simple": {
                "space": [10, 10], 
                "centers": [[3, 0.5], [5, 0.5], [7, 0.5], 
                            [5, 2.5], 
                            [3, 4.5], [5, 4.5], [7, 4.5], 
                            [5, 6.5],
                            [3, 8.5], [5, 8.5], [7, 8.5]],
                "background": "hobaggonu/hobaggonu.svg",
                "charImages": { 
                    "X": {"image": "general/blackpiece.svg", "scale": 1.5},
                    "O": {"image": "general/whitepiece.svg", "scale": 1.5},
                },
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_horses(variant_id):
    centers = [
        [100, 30],
        [149.4975, 50.5025],
        [170, 100],
        [149.4975, 149.4975],
        [100, 170],
        [50.5025, 149.4975],
        [30, 100],
        [50.5025, 50.5025],
        [100, 100],
    ]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [200, 200],
                "background": "horses/background.svg",
                "centers": centers,
                "charImages": {
                    "x": {"image": "general/bluepiece.svg", "scale": 25},
                    "o": {"image": "general/redpiece.svg", "scale": 25},
                },
                "arrowWidth": 2.5,
                "sounds": {
                    "x": "general/place.mp3",
                    "y": "general/slide.mp3",
                },
                "animationType": "simpleSlides",
            }
        }
    }

def get_jenga(variant_id):
    return {
        "defaultTheme": "simple",
        "themes": {
            "simple": {
                "space": [6, 12], 
                "centers": [             [3.5, 11.5], [4.5, 11.5], [5.5, 11.5], 
                            [0.5, 10.5], [1.5, 10.5], [2.5, 10.5],   
                                            [3.5, 9.5], [4.5, 9.5], [5.5, 9.5], 
                            [0.5, 8.5], [1.5, 8.5], [2.5, 8.5],   
                                            [3.5, 7.5], [4.5, 7.5], [5.5, 7.5], 
                            [0.5, 6.5], [1.5, 6.5], [2.5, 6.5],                                    
                                            [3.5, 5.5], [4.5, 5.5], [5.5, 5.5], 
                            [0.5, 4.5], [1.5, 4.5], [2.5, 4.5], 
                                            [3.5, 3.5], [4.5, 3.5], [5.5, 3.5], 
                            [0.5, 2.5], [1.5, 2.5], [2.5, 2.5], 
                                            [3.5, 1.5], [4.5, 1.5], [5.5, 1.5], 
                            [0.5, 0.5], [1.5, 0.5], [2.5, 0.5]],
                "background": "jenga/JengaBoard.svg",
                "charImages": { 
                    "J": {"image": "jenga/JengaPiece.svg", "scale": 0.9875},
                    "h": {"image": "general/basichitbox.svg", "scale": 0.9875}
                },
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_joust(variant_id):
    if variant_id not in ("4x4", "5x4"):
        return None
    r = int(variant_id[0])
    c = int(variant_id[2])
    d = max(r,c)
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [d, d],
                "background": f"joust/grid{variant_id}.svg",
                "centers": [[(i % c) + (1+d-c)/2, (i // c) + (1+d-r)/2] for i in range(r * c)],
                "charImages": {
                    "X": {"image": "chess/wikipedia/N.svg", "scale": 1},
                    "O": {"image": "chess/wikipedia/nn.svg", "scale": 1},
                    "B": {"image": "joust/B.svg", "scale": 1.005},
                },
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }


def get_kaninariebi(variant_id):
    dimensions = {'3x5': (3, 5), '4x5': (4, 5), '5x3': (5, 3)}.get(variant_id)
    if dimensions is None:
        return None
    rows, cols = dimensions
    # Every board is centered in a square area so all variants display with
    # the same overall shape, with the action buttons in a row below it.
    size = max(rows, cols)
    x_offset, y_offset = (size - cols) / 2, (size - rows) / 2
    # Row-major board indices agree with both game implementations. Reserve
    # the next five centers in GamesmanPy's UP, DOWN, YES, NO, END order.
    centers = [[x_offset + col + 0.5, y_offset + row + 0.5]
               for row in range(rows) for col in range(cols)]
    centers += [[size * fraction, size + 0.6]
                for fraction in (0.1, 0.3, 0.5, 0.7, 0.9)]
    return {
        "defaultTheme": "standard",
        "themes": {
            "standard": {
                "space": [size, size + 1.2],
                "centers": centers,
                "background": f"kaninariebi/board-{rows}x{cols}.svg",
                "charImages": {
                    "C": {"image": "kaninariebi/p1-crab.svg", "scale": 0.8},
                    "S": {"image": "kaninariebi/p1-shrimp.svg", "scale": 0.8},
                    "c": {"image": "kaninariebi/p2-crab.svg", "scale": 0.8},
                    "s": {"image": "kaninariebi/p2-shrimp.svg", "scale": 0.8},
                    **{token: {"image": f"kaninariebi/{action}.svg", "scale": size * 0.16}
                       for token, action in zip("UDYNE", ("up", "down", "yes", "no", "end"))},
                },
                "sounds": {
                    "x": "kaninariebi/slide.mp3",
                    "c": "general/slide.mp3",
                    "p": "general/place.mp3",
                },
                "arrowWidth": 0.08,
                "textButtonFontSize": 0.22,
                "animationType": "simpleSlides",
                "defaultAnimationWindow": [0, rows * cols],
            }
        }
    }

def get_kayles(variant_id):
    size = int(variant_id)
    if size == 1:
        centers = [[1, 0.9], [1, 1.6]]
    else:
        y = size / 2
        centers = [[0.5 + i, y] for i in range(size)] + [[0.5 + i, y + 0.7] for i in range(size)] \
        + [[0.75 + i, y + 0.7] for i in range(size)] + [[1.25 + i, y + 0.7] for i in range(size)]
    return {
        "ambience": "kayles/ambience.mp3",
        "defaultTheme": "kings",
        "themes": {
            "kings": {
                "space": [max(size, 2), max(size, 2)],
                "centers": centers,
                "background": "kayles/grid.svg",
                "charImages": {
                    "x": {"image": "kayles/x.svg", "scale": 1}
                },
                "circleButtonRadius": 0.12,
                "lineWidth": 0.1,
                "sounds": {"x": "kayles/strike.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_kaooa(variant_id):
    char_images = {
        "V": {"image": "kaooa/vulture.svg", "scale": 2}, 
        "C": {"image": "kaooa/crow.svg", "scale": 1.5}
    }

    centers = [
            [5.05, 0.6], [8.4, 3], [7.2, 7.1], [2.9, 7.1], [1.7, 3], 
            [5.9, 3], [6.3, 4.7], [5, 5.5], [3.6, 4.7], [4.1, 3], 
        ]
        
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [10, 8],
                "centers": centers,
                "background": "kaooa/file.svg",
                "charImages": char_images,
                "entitiesOverArrows": False,
                 "sounds": {
                    "x": "general/slide.mp3",
                    "y": "general/slide.mp3"  
                },
                "animationType": "simpleSlides",
            }
        }
    }

def get_klotski(variant_id):
    centers = [[i % 4 + 0.5, i // 4 + 0.5] for i in range(20)]
    offset_groups = [
        (3, 5, [(1, 0.5)]),
        (4, 4, [(0.5, 1)]),
        (3, 4, [(1, 1)]),
        (3, 5, [(1, -0.5), (1, 1.5), (-0.5, 0.5), (1.5, 0.5), (2.5, 0.5)]),
        (4, 4, [(0.5, -0.5), (0.5, 2.5), (-0.5, 1), (1.5, 1)]),
        (3, 4, [(1, 0.5), (1, -0.5), (1, 1.5), (1, 2.5), (0.5, 1), (-0.5, 1), (1.5, 1), (2.5, 1)]),
    ]
    for cols, rows, offsets in offset_groups:
        for dx, dy in offsets:
            centers += [[col + dx, row + dy] for col in range(cols) for row in range(rows)]

    match variant_id:
        case "donkey":
            bgs = {"default":   "klotski/goal_donkey_rounded.svg",
                   "sharp":     "klotski/goal_donkey_sharp.svg",
                   "wood":      "klotski/goal_donkey_rounded.svg",
                   "woodSharp": "klotski/goal_donkey_sharp.svg"}
        case "pennant":
            bgs = {"default":   "klotski/goal_pennant_rounded.svg",
                   "sharp":     "klotski/goal_pennant_sharp.svg",
                   "wood":      "klotski/goal_pennant_rounded.svg",
                   "woodSharp": "klotski/goal_pennant_sharp.svg"}
        case _:
            return None

    return {
        "defaultTheme": "default",
        "themes": {
            theme: {
                "space": [4, 5],
                "centers": centers,
                "background": bgs[theme],
                "charImages": {
                    "o": {"image": f"klotski/{theme}/tile_11.svg", "scale": 1.05},
                    "H": {"image": f"klotski/{theme}/tile_12L.svg", "scale": 1.05},
                    "h": {"image": f"klotski/{theme}/tile_12R.svg", "scale": 1.05},
                    "V": {"image": f"klotski/{theme}/tile_21T.svg", "scale": 1.05},
                    "v": {"image": f"klotski/{theme}/tile_21B.svg", "scale": 1.05},
                    "W": {"image": f"klotski/{theme}/tile_22TL.svg", "scale": 1.05},
                    "X": {"image": f"klotski/{theme}/tile_22TR.svg", "scale": 1.05},
                    "Y": {"image": f"klotski/{theme}/tile_22BL.svg", "scale": 1.05},
                    "Z": {"image": f"klotski/{theme}/tile_22BR.svg", "scale": 1.05},
                    "-": {"image": "general/basichitbox.svg", "scale": 0.01},
                    "↑": {"image": "general/basichitbox.svg", "scale": 0.01},
                    "↓": {"image": "general/basichitbox.svg", "scale": 0.01},
                    "←": {"image": "general/basichitbox.svg", "scale": 0.01},
                    "→": {"image": "general/basichitbox.svg", "scale": 0.01},
                },
                "arrowWidth": 0.1,
                "entitiesOverArrows": False,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
            for theme in ("default", "sharp", "wood", "woodSharp")
        }
    }

def get_konane(variant_id):
    def konane_iadata(rows, cols):
        rc = rows * cols
        return {
            "defaultTheme": "regular",
            "themes": {
                "regular": {
                    "space": [cols * 10, rows * 10],
                    "background": f"konane/grid{rows}x{cols}.svg",
                    "centers": [[i % cols * 10 + 5, i // cols * 10 + 5] for i in range(rc)],
                    "charImages": {
                        "x": {"image": "general/whitepiece.svg", "scale": 9},
                        "o": {"image": "general/blackpiece.svg", "scale": 9},
                        "h": {"image": "general/basichitbox.svg", "scale": 10}
                    },
                    "sounds": {"x": "general/remove.mp3", "y": "general/slide.mp3"},
                    "animationType": "simpleSlides"
                }
            }
        }
        
    if variant_id in ("4x4", "4x5", "5x5", "5x6", "6x6"):
        return konane_iadata(int(variant_id[0]), int(variant_id[-1]))
    return None

def get_legrec(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [4, 4],
                "centers": [[i % 4 + 0.5, i // 4 + 0.5] for i in range(16)],
                "background": "legrec/grid.svg",
                "charImages": {
                    "X": {"image": "general/whitepiece.svg", "scale": 1},
                    "O": {"image": "general/blackpiece.svg", "scale": 1}
                },
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_lewthwaitesgame(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [50, 50],
                "centers": [[i % 5 * 10 + 5, i // 5 * 10 + 5] for i in range(25)],
                "background": "lewthwaitesgame/grid.svg",
                "charImages": {
                    "W": {"image": "general/whitepiece.svg", "scale": 7},
                    "B": {"image": "general/blackpiece.svg", "scale": 7},
                },
                "entitiesOverArrows": True,
                "arrowWidth": 1,
                "sounds": {
                    "x": "general/slide.mp3",
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_lgame(variant_id):
    centers = [[i % 4 + 0.5, i // 4 + 0.5] for i in range(16)] + [[-99, 99]] * 5 # 5 multipartchars
    centers += [
        [0.15, 0.15], [1.15, 0.15], [2.15, 0.15], [0.15, 1.15], [1.15, 1.15], [2.15, 1.15],
        [1.85, 0.15], [2.85, 0.15], [3.85, 0.15], [1.85, 1.15], [2.85, 1.15], [3.85, 1.15],
        [3.85, 0.75], [3.85, 1.75], [3.85, 2.15], [2.85, 0.75], [2.85, 1.75], [2.85, 2.15],
        [3.375, 1.85], [3.375, 2.85], [3.375, 3.85], [2.375, 1.85], [2.375, 2.25], [2.85, 3.25],
        [3.85, 3.85], [2.85, 3.85], [1.85, 3.85], [3.85, 2.85], [2.85, 2.85], [1.85, 2.85], 
        [2.15, 3.85], [1.15, 3.85], [0.15, 3.85], [2.15, 2.85], [1.15, 2.85], [0.15, 2.85], 
        [0.625, 3.85], [0.625, 2.85], [0.625, 1.85], [1.15, 3.25], [1.625, 2.25], [1.625, 1.85], 
        [0.15, 2.15], [0.15, 1.75], [0.15, 0.75], [1.15, 2.15], [1.15, 1.75], [1.15, 0.75]
    ] # L-shaped move button centers, 6 centers for each of 8 L-piece orientations
    char_images = {
        c: {
            "image": f"lgame/{c}.svg", "scale": 1 if c.isalpha() else 0.6
        } for c in 'WG12345678'
    }
    char_images |= {
        c: {
            "image": f"lgame/{c}.svg", "scale": 5
        } for c in 'HIJKLMNO'
    }
    char_images |= {
        c: {
            "image": f"lgame/{c}{c}.svg", "scale": 5
        } for c in 'hijklmno'
    }
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [4, 4],
                "centers": centers,
                "background": "lgame/grid.svg",
                "charImages": char_images,
                "arrowWidth": 0.035,
                "sounds": {
                    "x": "general/place.mp3",
                    "y": "general/remove.mp3",
                    "z": "general/slide.mp3"
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_lightsout(variant_id):
    sideLength = int(variant_id)
    sL2 = sideLength * sideLength
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [sideLength, sideLength],
                "centers": [[i % sideLength + 0.5, i // sideLength + 0.5] for i in range(sL2)],
                "background": "lightsout/background.svg",
                "charImages": {
                    c: {"image": f"lightsout/{c}.svg", "scale": 1} for c in "01t"
                },
                "sounds": {"x": "general/remove.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_lite3(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [30, 30],
                "centers": [[x % 3 * 10 + 5, x // 3 * 10 + 5] for x in range(9)],
                "background": "ttt/3x3grid.svg",
                "charImages": {
                    "a": {"image": "ttt/o.svg", "scale": 3},
                    "b": {"image": "ttt/o.svg", "scale": 6},
                    "c": {"image": "ttt/o.svg", "scale": 9},
                    "1": {"image": "ttt/x.svg", "scale": 3},
                    "2": {"image": "ttt/x.svg", "scale": 6},
                    "3": {"image": "ttt/x.svg", "scale": 9},
                    "h": {"image": "general/basichitbox.svg", "scale": 9}
                },
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_lunarlockout(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [7, 7],
                "centers": [[col + 0.5, row + 0.5] for row in range(7) for col in range(7)],
                "background": "lunarlockout/board.svg",
                "charImages": {
                    "0": {"image": "lunarlockout/robotcat0.svg", "scale": 1},
                    "1": {"image": "lunarlockout/robotcat1.svg", "scale": 1},
                    "2": {"image": "lunarlockout/robotcat2.svg", "scale": 1},
                    "3": {"image": "lunarlockout/robotcat3.svg", "scale": 1},
                    "4": {"image": "lunarlockout/robotcat4.svg", "scale": 1},
                    "5": {"image": "lunarlockout/robotcat5.svg", "scale": 1},
                },
                "arrowWidth": 0.06,
                "entitiesOverArrows": True,
                "animationType": "simpleSlides",
                "sounds": {
                    "1": "general/place.mp3",
                    "2": "general/place.mp3",
                    "3": "general/place.mp3",
                    "4": "general/place.mp3",
                    "5": "general/place.mp3",
                    }
            }
        }
    }

def get_marblecircuit(variant_id):
    """
    Marble Circuit: Board.svg viewBox 0 0 960 720.

    Same slot indexing as GamesmanPy marble_circuit.py (PYRAMID_10_TOPOLOGY_CORNERS comment):
      layout 0 / 1,2 / 3,4,5 / 6,7,8,9 — apex up, bottom row left→right is 6..9.

    Autogui board: 10 slot chars + TOYM + 4 rem digits + 5 goal digits + 5 exit-result digits.
    Centers: 0–9 slots; 10–13 inv icons; 14–17 inv counts; 18–22 goals (large); 23–27 results (small, BR of goal);
    28–49 pad; 50–89 place quads; 90 confirm (A_c_90); 91–100 remove (A_u_91+s).

    Slot centers: analytic pyramid matching Board.svg diamond step (first tile in Board uses S=62.393707).
    """
    # Step and apex Y from Board.svg first #d0e0e3 diamond (marble_circuit grid).
    _S = 62.393707
    _cx = 480.0
    _y0 = 272.81628
    _rows = [
        [(_cx, _y0)],
        [(_cx - _S, _y0 + _S), (_cx + _S, _y0 + _S)],
        [(_cx - 2 * _S, _y0 + 2 * _S), (_cx, _y0 + 2 * _S), (_cx + 2 * _S, _y0 + 2 * _S)],
        [
            (_cx - 3 * _S, _y0 + 3 * _S),
            (_cx - _S, _y0 + 3 * _S),
            (_cx + _S, _y0 + 3 * _S),
            (_cx + 3 * _S, _y0 + 3 * _S),
        ],
    ]
    # Nudge pyramid + on-board pieces to align with Board.svg chutes / cells (was too far up-left).
    _piece_shift_x = 0.2
    _piece_shift_y = 0.3
    slot_centers = [
        [round(x + _piece_shift_x, 5), round(y + _piece_shift_y, 5)]
        for row in _rows
        for x, y in row
    ]
    # Inventory row — low on the 720 canvas so it does not overlap exit triangles.
    _inv_shift_x = 28.0
    _inv_x = [200.0 + _inv_shift_x, 360.0 + _inv_shift_x, 520.0 + _inv_shift_x, 680.0 + _inv_shift_x]
    # Full-size inventory icons: low enough to clear the grey board card, still within viewBox height 720.
    _inv_icon_y = 680.0
    # Count digits sit bottom-right of each block (piece_scale 118 → half-extent ~59; text stays inside viewBox).
    _inv_text_br_dx = 45.0
    _inv_text_br_dy = 40.0
    inv_icon_centers = [[round(_inv_x[i], 5), _inv_icon_y] for i in range(4)]
    inv_text_centers = [
        [
            round(_inv_x[i] + _inv_text_br_dx, 5),
            round(_inv_icon_y + _inv_text_br_dy, 5),
        ]
        for i in range(4)
    ]
    # Exit HUD: goal (18–22) centered in pocket; result (23–27) bottom-right of goal.
    _gx = [230.36707, 355.18335, 479.9996, 604.8172, 729.6335]
    _goal_y = 530.0
    _res_dx, _res_dy = 20.0, 10.0
    exit_goal_centers = [[round(_gx[i], 5), _goal_y] for i in range(5)]
    exit_result_centers = [
        [round(_gx[i] + _res_dx, 5), round(_goal_y + _res_dy, 5)] for i in range(5)
    ]
    # Pad 28–49 (board string length 28 before quadrants).
    _pad_centers = [[480.0, 360.0] for _ in range(22)]
    # Quadrant hit targets: A_t/o/y/m_<50+4*slot+k> (k=0..3). Smaller offset → closer to cell center, more edge margin.
    _q_off = 31.0
    _quad_offsets = [(0.0, -_q_off), (_q_off, 0.0), (0.0, _q_off), (-_q_off, 0.0)]
    quad_centers = []
    for s in range(10):
        cx, cy = slot_centers[s]
        for dx, dy in _quad_offsets:
            quad_centers.append([round(cx + dx, 5), round(cy + dy, 5)])
    # Drop / confirm: right of the flat grey bar under the 8 ball chutes (Board.svg ~upper area).
    _confirm_center = [[798.0, 188.0]]
    _remove_centers = [[round(slot_centers[s][0], 5), round(slot_centers[s][1], 5)] for s in range(10)]
    centers = (
        slot_centers
        + inv_icon_centers
        + inv_text_centers
        + exit_goal_centers
        + exit_result_centers
        + _pad_centers
        + quad_centers
        + _confirm_center
        + _remove_centers
    )
    # ~62.4 px between neighbor centers in 960-space. entityScaleBoost (GamesmanUni) nudges larger.
    piece_scale = 118
    # Quadrant move buttons (t/o/y/m): area ≤ 1/4 of board pieces → scale ≤ piece_scale/2 (=59).
    move_btn_scale = 56
    inv_icon_scale = 118
    pieces = {
        "1": {"image": "marble_circuit/Teal.svg", "scale": piece_scale},
        "2": {"image": "marble_circuit/Orange.svg", "scale": piece_scale},
        "3": {"image": "marble_circuit/Yellow.svg", "scale": piece_scale},
        "4": {"image": "marble_circuit/Magenta.svg", "scale": piece_scale},
        "T": {"image": "marble_circuit/Teal.svg", "scale": inv_icon_scale},
        "O": {"image": "marble_circuit/Orange.svg", "scale": inv_icon_scale},
        "Y": {"image": "marble_circuit/Yellow.svg", "scale": inv_icon_scale},
        "M": {"image": "marble_circuit/Magenta.svg", "scale": inv_icon_scale},
        "t": {"image": "marble_circuit/Teal.svg", "scale": move_btn_scale},
        "o": {"image": "marble_circuit/Orange.svg", "scale": move_btn_scale},
        "y": {"image": "marble_circuit/Yellow.svg", "scale": move_btn_scale},
        "m": {"image": "marble_circuit/Magenta.svg", "scale": move_btn_scale},
        "a": {"image": "general/0.svg", "scale": 72},
        "b": {"image": "general/1.svg", "scale": 72},
        "d": {"image": "general/2.svg", "scale": 72},
        "e": {"image": "general/3.svg", "scale": 72},
        "f": {"image": "general/4.svg", "scale": 72},
        "g": {"image": "general/5.svg", "scale": 72},
        "h": {"image": "general/6.svg", "scale": 72},
        "i": {"image": "general/7.svg", "scale": 72},
        "j": {"image": "general/8.svg", "scale": 72},
        "k": {"image": "general/9.svg", "scale": 72},
        "F": {"image": "general/0.svg", "scale": 78},
        "G": {"image": "general/1.svg", "scale": 78},
        "H": {"image": "general/2.svg", "scale": 78},
        "I": {"image": "general/3.svg", "scale": 78},
        "J": {"image": "general/4.svg", "scale": 78},
        "K": {"image": "general/5.svg", "scale": 78},
        "L": {"image": "general/6.svg", "scale": 78},
        "N": {"image": "general/7.svg", "scale": 78},
        "P": {"image": "general/8.svg", "scale": 78},
        "Q": {"image": "general/9.svg", "scale": 78},
        "R": {"image": "general/0.svg", "scale": 66},
        "U": {"image": "general/1.svg", "scale": 66},
        "V": {"image": "general/2.svg", "scale": 66},
        "W": {"image": "general/3.svg", "scale": 66},
        "X": {"image": "general/4.svg", "scale": 66},
        "Z": {"image": "general/5.svg", "scale": 66},
        "A": {"image": "general/6.svg", "scale": 66},
        "B": {"image": "general/7.svg", "scale": 66},
        "C": {"image": "general/8.svg", "scale": 66},
        "D": {"image": "general/9.svg", "scale": 66},
    }
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [960, 720],
                "centers": centers,
                "background": "marble_circuit/Board.svg",
                "charImages": pieces,
                "entityScaleBoost": 1.107,
                "textEntityFontSize": 22,
                "circleButtonRadius": 8,
                "defaultAnimationWindow": [0, 10],
                "entitiesOverArrows": True,
                "animationType": "entityFade",
            }
        },
    }

def get_mutorere(variant_id):
    return {
        "defaultTheme": "octagon",
        "themes": {
            "octagon": {
                "space": [100, 100],
                "centers": [ [50 + 17 * x, 50 + 17 * y] for x, y in 
                    [[0, 0], [-1, -2.41421], [-2.41421, -1], [-2.41421, 1], [-1, 2.41421],
                     [1, 2.41421], [2.41421, 1], [2.41421, -1], [1, -2.41421]]
                ],
                "background": "mutorere/board.svg",
                "charImages": {
                    "x": {"image": "general/bluepiece.svg", "scale": 10},
                    "o": {"image": "general/redpiece.svg", "scale": 10}
                },
                "entitiesOverArrows": True,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_neutron(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [5, 5],
                "centers": [[i % 5 + 0.5, i // 5 + 0.5] for i in range(25)],
                "background": "general/checkerboard_gray_5x5.svg",
                "charImages": {
                    "X": {"image": "general/bluepiece.svg", "scale": 1},
                    "O": {"image": "general/redpiece.svg", "scale": 1},
                    "N": {"image": "general/whitepiece.svg", "scale": 1}
                },
                "entitiesOverArrows": True,
                "arrowWidth": 0.06,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_nim(variant_id):
    try:
        piles = variant_id.split('_')
        for i in range(len(piles)):
            piles[i] = int(piles[i])
    except Exception as err:
        return None
    
    height = 0.5
    width = 1
    
    m, n = max(piles), len(piles)
    adjusted_m, adjusted_n = m * height + 2, (n * 2 + 1) * width
    sideLength = max(adjusted_m, adjusted_n)
    h_spacing = (sideLength - n) / (n + 1) + 1 # spacing between pile x-centers
    x = h_spacing - 0.5 # x-coordinate of starting pile
    
    centers = []
    labels = []
    for i in range(len(piles)):
        pile_size = piles[i]
        for j in range(pile_size):
            centers.append([x, sideLength - 1.5 - height * j])
        labels.append([x, sideLength - 0.5])
        x += h_spacing
    
    centers += labels
    textEntityFontSize = 1

    return {
        "defaultTheme": "kings",
        "themes": {
            "kings": {
                "space": [sideLength, sideLength],
                "centers": centers,
                "background": "nim/grid.svg",
                "charImages": {
                    "x": {"image": "nim/x.svg", "scale": 1},
                    "t": {"image": "nim/t.svg", "scale": 1}
                },
                "textEntityFontSize": textEntityFontSize,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_ninemensmorris(variant_id):
    sounds = {
        "x": "general/place.mp3",
        "y": "general/slide.mp3",
        "z": "general/remove.mp3"
    }
    if variant_id == "regular":
        numbers = {n: {"image": f"general/{n}.svg", "scale": 100} for n in '0123456789'}
        centers = [
            [40, 20], [160, 20], [280, 20], [80, 60], [160, 60], [240, 60], [120, 100], [160, 100],
            [200, 100], [40, 140], [80, 140], [120, 140], [200, 140], [240, 140], [280, 140],
            [120, 180], [160, 180], [200, 180], [80, 220], [160, 220], [240, 220], [40, 260],
            [160, 260], [280, 260], [145, 140], [175, 140], [-999, -999], [-999, -999] 
        ]
        return {
            "defaultTheme": "wikipedia",
            "themes": {
                "wikipedia": {
                    "space": [300, 300],
                    "centers": centers,
                    "background": "369mm/board.svg",
                    "charImages": numbers | {
                        "B": {"image": "general/blackpiece.svg", "scale": 28.6},
                        "W": {"image": "general/whitepiece.svg", "scale": 28.6},
                        "z": {"image": "369mm/z.svg", "scale": 38}
                    },
                    "arrowWidth": 5,
                    "sounds": sounds,
                    "animationType": "simpleSlides",
                    "defaultAnimationWindow": [0, 24]
                }
            }
        }
    elif variant_id == "6mmNoFly":
        numbers = {n: {"image": f"general/{n}.svg", "scale": 90} for n in '0123456'}
        centers = [
            [30, 20], [110, 20], [190, 20], [70, 60], [110, 60], [150, 60], [30, 100], [70, 100],
            [150, 100], [190, 100], [70, 140], [110, 140], [150, 140], [30, 180], [110, 180],
            [190, 180], [95, 100], [125, 100], [-999, -999], [-999, -999]
        ]
        return {
            "defaultTheme": "wikipedia",
            "themes": {
                "wikipedia": {
                    "space": [220, 220],
                    "centers": centers,
                    "background": "369mm/board6mm.svg",
                    "charImages": numbers | {
                        "B": {"image": "general/blackpiece.svg", "scale": 23},
                        "W": {"image": "general/whitepiece.svg", "scale": 23},
                        "z": {"image": "369mm/z.svg", "scale": 31}
                    },
                    "arrowWidth": 4,
                    "sounds": sounds,
                    "animationType": "simpleSlides",
                    "defaultAnimationWindow": [0, 16]
                }
            }
        }
    else:
        return None

def get_notakto(variant_id):
    def ttt(x, y):
        # Return 9 tic-tac-toe grid coordinates given center of top left
        return [[x + 22 * (i % 3), y + 22 * (i // 3)] for i in range(9)]
    
    notakto_iadata = {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "charImages": {
                    "X": {"image": "notakto/x.svg", "scale": 22},
                    "h": {"image": "general/basichitbox.svg", "scale": 20}
                },
                "sounds": {"x": "general/remove.mp3"},
                "animationType": "entityFade"
            }
        }
    }
    notakto_basic_theme = notakto_iadata["themes"]["basic"]

    if variant_id == "regular":
        notakto_basic_theme["space"] = [66, 66]
        notakto_basic_theme["background"] = "notakto/grid1.svg"
        notakto_basic_theme["centers"] = ttt(11, 11)
    elif variant_id == "board2":
        notakto_basic_theme["space"] = [136, 66]
        notakto_basic_theme["background"] = "notakto/grid2.svg"
        notakto_basic_theme["centers"] = ttt(11, 11) + ttt(81, 11)
    elif variant_id == "board3":
        notakto_basic_theme["space"] = [136, 136]
        notakto_basic_theme["background"] = "notakto/grid3.svg"
        notakto_basic_theme["centers"] = ttt(11, 11) + ttt(81, 11) + ttt(46, 81)
    else:
        return None
    return notakto_iadata

def get_npuzzle(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [3, 3],
                "centers": [[i % 3 + 0.5, i // 3 + 0.5] for i in range(9)],
                "charImages": {
                    str(n): {"image": f"npuzzle/{n}.svg", "scale": 1} for n in range(1, 9)
                },
                "entitiesOverArrows": True,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_eightball(variant_id):
    return {
        "ambience": "billiards/billiards_ambience.mp3",
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [3, 3],
                "centers": [[i % 3 + 0.5, i // 3 + 0.5] for i in range(9)],
                # change
                "background": "eightball/pool_table_with_lines_light.svg",
                "charImages": {
                    str(n): {"image": f"eightball/eightball{n}.svg", "scale": 1.1} for n in range(1, 9)
                },
                "entitiesOverArrows": False,
                "arrowWidth": 0.1,
                "sounds": {"x": "billiards/pool_table_break.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_nqueens(variant_id):
    N = int(variant_id)
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [N, N],
                "centers": [[i % N + 0.5, i // N + 0.5] for i in range(N * N)],
                "background": f"nqueens/grid{N}.svg",
                "charImages": {
                    "Q": {"image": "chess/wikipedia/Q.svg", "scale": 1},
                    "h": {"image": "general/basichitbox.svg", "scale": 1}
                },
                "sounds": {"x": "general/remove.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_nutictactoe(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [5, 5],
                "centers": [[i % 4 + 1, i // 4 + 0.5] for i in range(20)],
                "background": "nutictactoe/board.svg",
                "charImages": {
                    "X": {"image": "ttt/x.svg", "scale": 1},
                    "O": {"image": "ttt/o.svg", "scale": 1}
                },
                "arrowWidth": 0.075,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_4squaretictactoe(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [400, 400],
                "centers": [[(i % 4 + 0.5) * 100, (i // 4 + 0.5) * 100] for i in range(16)],
                "background": "4squaretictactoe/board.svg", 
                "charImages": {
                    "X": {"image": "ttt/x.svg", "scale": 99},
                    "O": {"image": "ttt/o.svg", "scale": 99},
                    "t": {"image": "general/basichitbox.svg", "scale": 99}
                },  
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_oddoreven(variant_id):
    ctrs = [[i * 10 + 5, 10] for i in range(15)]
    ctrs += [[30 + i % 2 * 10, 90 - i // 2 * 10] for i in range(12)]
    ctrs += [[110 + i % 2 * 10, 90 - i // 2 * 10] for i in range(12)]
    ctrs += [[75, 25], [35, 105], [115, 105]]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [150, 150],
                "centers": ctrs,
                "background": "oddoreven/board.svg",
                "charImages": {
                    "n": {"image": "oddoreven/n.svg", "scale": 10},
                    "x": {"image": "general/bluepiece.svg", "scale": 10},
                    "o": {"image": "general/redpiece.svg", "scale": 10}
                },
                "textEntityFontSize": 10,
                "textButtonFontSize": 8,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_othello(variant_id):
    from .shard_solver import BOARDS
    if variant_id in BOARDS:
        rows, cols = BOARDS[variant_id]
        theme = {
            "space": [10 * cols, 10 * (rows + 1)],
            "centers": [[5 + 10 * (i % cols), 5 + 10 * (i // cols)]
                        for i in range(rows * cols)] + [[5 * cols, 10 * rows + 5]],
            "background": f"othello/shard-{variant_id}.svg",
            "charImages": {
                "B": {"image": "general/blackpiece.svg", "scale": 9},
                "W": {"image": "general/whitepiece.svg", "scale": 9},
                "h": {"image": "general/basichitbox.svg", "scale": 9},
                "P": {"image": "othello/P.svg", "scale": 7},
            },
            "sounds": {"x": "general/place.mp3"},
            "animationType": "entityFade",
        }
        return {"defaultTheme": "regular", "themes": {"regular": theme}}
    char_images = {
        "B": {"image": "general/blackpiece.svg", "scale": 9},
        "W": {"image": "general/whitepiece.svg", "scale": 9},
        "h": {"image": "general/basichitbox.svg", "scale": 10},
        "P": {"image": "othello/P.svg", "scale": 6}
    }
    char_images.update({f"{i}": {"image": f"general/{i}.svg", "scale": 20} for i in range(10)})
    centers = [[5 + i % 4 * 10, 5 + i // 4 * 10] for i in range(16)]
    centers += [[3, 45], [7, 45], [33, 45], [37, 45], [20, 45]]
    centers = [[x + 0.06, y + 0.06] for x, y in centers]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [40.12, 50],
                "centers": centers,
                "background": "othello/grid.svg",
                "charImages": char_images,
                "sounds": {"x": "general/place.mp3", "y": "general/remove.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_pancakes(variant_id):
    rows = int(variant_id)
    height = 1.25 * rows
    centers = [[8, height - 0.5 - (1.25 * i)] for i in range(rows)]
    space = [16, height]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": space,
                "centers": centers,
                "charImages": {
                    "1": {"image": "pancakes/pancake1.svg", "scale": 15},
                    "2": {"image": "pancakes/pancake2.svg", "scale": 15},
                    "3": {"image": "pancakes/pancake3.svg", "scale": 15},
                    "4": {"image": "pancakes/pancake4.svg", "scale": 15},
                    "5": {"image": "pancakes/pancake5.svg", "scale": 15},
                    "6": {"image": "pancakes/pancake6.svg", "scale": 15},
                    "7": {"image": "pancakes/pancake7.svg", "scale": 15},
                    "8": {"image": "pancakes/pancake8.svg", "scale": 15},
                    "a": {"image": "pancakes/pancake1f.svg", "scale": 15},
                    "b": {"image": "pancakes/pancake2f.svg", "scale": 15},
                    "c": {"image": "pancakes/pancake3f.svg", "scale": 15},
                    "d": {"image": "pancakes/pancake4f.svg", "scale": 15},
                    "e": {"image": "pancakes/pancake5f.svg", "scale": 15},
                    "f": {"image": "pancakes/pancake6f.svg", "scale": 15},
                    "g": {"image": "pancakes/pancake7f.svg", "scale": 15},
                    "h": {"image": "pancakes/pancake8f.svg", "scale": 15},
                },
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_pegsolitaire(variant_id):
    scale = 18
    arrowWidth = 2
    ctrs = []
    if variant_id == 'triangle':
        ctrs = [[50, 12.2398], [40.15, 29.3005], [59.85, 29.3005], [30.3, 46.3612], [50, 46.3612], [69.7, 46.3612], [20.45, 63.4219], [40.15, 63.4219], [59.85, 63.4219], [79.55, 63.4219], [10.6, 80.4826], [30.3, 80.4826], [50, 80.4826], [69.7, 80.4826], [89.4, 80.4826]]
    elif variant_id == 'star':
        ctrs = [[50, 12.2398], [20.45, 29.3005], [40.15, 29.3005], [59.85, 29.3005], [79.55, 29.3005], [30.3, 46.3612], [50, 46.3612], [69.7, 46.3612], [20.45, 63.4219], [40.15, 63.4219], [59.85, 63.4219], [79.55, 63.4219], [50, 80.4826]]
    elif variant_id == 'trapezoid':
        ctrs = [[28.7857, 29.1562], [42.9286, 29.1562], [57.0714, 29.1562], [71.2143, 29.1562], [21.7143, 41.4043], [35.8571, 41.4043], [50.0, 41.4043], [64.1429, 41.4043], [78.2857, 41.4043], [14.6429, 53.6523], [28.7857, 53.6523], [42.9286, 53.6523], [57.0714, 53.6523], [71.2143, 53.6523], [85.3571, 53.6523], [7.5714, 65.9004], [21.7143, 65.9004], [35.8571, 65.9004], [50.0, 65.9004], [64.1429, 65.9004], [78.2857, 65.9004], [92.4286, 65.9004]]
        scale = 13
        arrowWidth = 1.25
    # elif variant_id == 'cross':
    #     ctrs = [[35.8571, 7.5714], [50.0, 7.5714], [64.1429, 7.5714], [35.8571, 21.7143], [50.0, 21.7143], [64.1429, 21.7143], [7.5714, 35.8571], [21.7143, 35.8571], [35.8571, 35.8571], [50.0, 35.8571], [64.1429, 35.8571], [78.2857, 35.8571], [92.4286, 35.8571], [7.5714, 50.0], [21.7143, 50.0], [35.8571, 50.0], [50.0, 50.0], [64.1429, 50.0], [78.2857, 50.0], [92.4286, 50.0], [7.5714, 64.1429], [21.7143, 64.1429], [35.8571, 64.1429], [50.0, 64.1429], [64.1429, 64.1429], [78.2857, 64.1429], [92.4286, 64.1429], [35.8571, 78.2857], [50.0, 78.2857], [64.1429, 78.2857], [35.8571, 92.4286], [50.0, 92.4286], [64.1429, 92.4286]]
    #     scale = 6.5
    #     arrowWidth = 1.25
    else:
        return None
    return {
        'defaultTheme': 'regular',
        'themes': {
            "regular": {
                'space': [100, 100],
                'background': f'pegsolitaire/{variant_id}.svg',
                'centers': ctrs,
                'charImages': {c: {'image': 'general/brownpiece.svg', 'scale': scale} for c in 'abcd'},
                'arrowWidth': arrowWidth,
                'sounds': {'x': 'general/slideThenRemove.mp3'},
                'animationType': 'simpleSlides'
            },
        }
    }

def get_dorvoncag(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [100, 100],
                # 0: centre, 1: top-right, 2: top-left, 3: bottom-left, 4: bottom-right
                "centers": [[50, 50], [90, 10], [10, 10], [10, 90], [90, 90]],
                "background": "dorvoncag/board.svg",
                "charImages": {
                    "x": {"image": "general/bluepiece.svg", "scale": 15},
                    "o": {"image": "general/redpiece.svg", "scale": 15}
                },
                "entitiesOverArrows": True,
                "sounds": {
                    "x": "general/slide.mp3"
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_ponghauki(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [100, 100], 
                "centers": [[10, 10], [90, 10], [50, 50], [10, 90], [90, 90]],
                "background": "ponghauki/board.svg",
                "charImages": {
                    "x": {"image": "general/bluepiece.svg", "scale": 15},
                    "o": {"image": "general/redpiece.svg", "scale": 15}
                },
                "entitiesOverArrows": True,
                "sounds": {
                    "x": "general/slide.mp3"
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_quickchess(variant_id):
    pieces = {"Q": "Q", "R": "R", "K": "K", "q": "qq", "r": "rr", "k": "kk"}
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [4, 3],
                "centers": [[i // 3 + 0.5, i % 3 + 0.5] for i in range(12)],
                "background": "quickchess/grid.svg",
                "charImages": {
                    c: {"image": f"chess/wikipedia/{pieces[c]}.svg", "scale": 1} for c in pieces
                },
                "sounds": {
                    "x": "general/slide.mp3",
                    "y": "general/slideThenRemove.mp3"
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_quickcross(variant_id):
    centers = [[i % 4 * 100 + 50, i // 4 * 100 + 50] for i in range(16)] # cross centers
    cross_left = [[x - 32, y] for x, y in centers] # 16-31: left coord for hori move button
    cross_right = [[x + 32, y] for x, y in centers] # 32-47: right coord for hori move button
    cross_top = [[x, y - 32] for x, y in centers] # 48-63: top coord for vert move button
    cross_bottom = [[x, y + 32] for x, y in centers] # 64-79: bottom coord for vert move button
    centers = centers + cross_left + cross_right + cross_top + cross_bottom

    return {
        "defaultTheme": "moffitt", #because Cameron and Arihant worked in Moffitt
        "themes": {
            "moffitt": {
                "space": [400, 400],
                "centers": centers,
                "background": "quickcross/background.svg",
                "charImages": {
                    "v": {"image": "quickcross/V.svg", "scale": 70},
                    "h": {"image": "quickcross/H.svg", "scale": 70},
                    "r": {"image": "quickcross/rotate.svg", "scale": 70}
                },
                "lineWidth": 6,
                "sounds": {
                    "x": "general/place.mp3",
                    "y": "general/remove.mp3"
                },
                "animationType": "entityFade"
            }
        }
    }

def get_quixo(variant_id):
    def helper(side_length):
        max_size = side_length * 4
        src_centers = [[i, j] for j in range(2, max_size + 1, 4) for i in range(2, max_size + 1, 4) ]
        right_centers = [[i + 2, j] for i, j in src_centers]
        left_centers = [[i - 2, j] for i, j in src_centers]
        down_centers = [[i, j + 2] for i, j in src_centers]
        up_centers = [[i, j - 2] for i, j in src_centers]
        centers = src_centers + right_centers + left_centers + down_centers + up_centers
        
        return {
            "defaultTheme": "regular",
            "themes": {
                "regular": {
                    "space": [max_size, max_size],
                    "centers": centers,
                    "charImages": {
                        "X": {"image": "quixo/x.svg", "scale": 4},
                        "O": {"image": "quixo/o.svg", "scale": 4}, 
                        "B": {"image": "quixo/blank.svg", "scale": 4}
                    },
                    "arrowWidth": 0.1,
                    "sounds": {"x": "general/slide.mp3"},
                    "animationType": "entityFade"
                }
            }
        }
    
    if variant_id == "5x5": 
        return helper(5)
    if variant_id == "4x4": 
        return helper(4)
    if variant_id == "3x3":
        return helper(3)

def get_rubikscube(variant_id):
    # Color Centers
    centers = [
        [38.75, 41.25], [38.75, 31.25], [46.25, 43.75], [46.25, 33.75],
        [8.75, 28.75], [16.25, 26.5], [8.75, 18.75], [16.25, 16.5],
        [42.5, 25], [50, 22.5], [50, 27.5], [57.5, 25],
        [53.75, 33.75], [61.25, 31.25], [53.75, 43.75], [61.25, 41.25],
        [83.75, 16.5], [83.75, 26.5], [91.25, 18.75], [91.25, 28.75],
        [50, 67.5], [42.5, 70], [57.5, 70], [50, 72.5]
    ]

    # Arrow Endpoints
    centers += [
        [48.5,53.5],[33.5,48.5], [1,17],[1,33], [33.5,21.5],[48.5,16.5], [69, 27],[69, 43],
        [96.5,11.5],[81.5,6.5], [51.5,78.5],[66.5,73.5], [31, 27],[31, 43], [3.5,11.5],[18.5,6.5],
        [66.5,21.5],[51.5,16.5], [51.5,53.5],[66.5,48.5], [99,17],[99,33], [48.5,78.5],[33.5,73.5],
    ]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [100, 100],
                "centers": centers,
                "foreground": "rubikscube/fg.svg",
                "charImages": {
                    c: {"image": f"rubikscube/{c}.svg", "scale": 100} for c in 'abcdefghijklmnopqr'
                },
                "arrowWidth": 1,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_rubiksmagic(variant_id):
    entity_ctrs = [[i % 4 + 0.5, i // 4 + 0.5] for i in range(16)]
    up_button_ctrs = [[x - 0.2, y] for x, y in entity_ctrs]
    down_button_ctrs = [[x + 0.2, y] for x, y in entity_ctrs]
    char_images = {c: {"image": f"rubiksmagic/{c if c.isupper() else c+c}.svg", "scale": 1} for c in 'UuDd'} |\
          {c: {"image": f"rubiksmagic/{c}.svg", "scale": 0.4} for c in 'pqrs'}
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [4, 4],
                "centers": entity_ctrs + up_button_ctrs + down_button_ctrs,
                "background": "rubiksmagic/background.svg",
                "charImages": char_images,
                "entitiesOverArrows": True,
                "arrowWidth": 0.1,
                "sounds": {"x": "general/remove.mp3", "y": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_rushhour(variant_id):
    pieces = {
        "L": "left", "m": "horizontal", "R": "right", "T": "top",
        "M": "vertical", "B": "bottom", "1": "left_red", "2": "right_red"
    }
    scale, st = 12.375, 6.6875
    centers = [[st + i % 6 * scale, st + i // 6 * scale] for i in range(36)]
    centers += [[81.4375, 31.4375], [93.8125, 31.4375]] # Location of car when it escapes grid
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [100, 100],
                "centers": centers,
                "background": "rushhour/grid.svg",
                "charImages": {
                    p: {"image": f"rushhour/{pieces[p]}.svg", "scale": scale * 1.05} for p in pieces
                },
                "arrowWidth": 1,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_shifttactoe(variant_id):
    centers = [[i % 3 + 3.5, i // 3 + 2.5] for i in range(9)] * 2
    centers += [[i % 3 + 3.5, i // 3 + 0.5] for i in range(6)]
    centers += [[i % 3, i // 3 + 2.5] for i in range(9)]
    centers += [[i % 3 + 7, i // 3 + 2.5] for i in range(9)]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [9, 6],
                "centers": centers,
                "foreground": "shifttactoe/foreground.svg",
                "charImages": {
                    "S": {"image": "shifttactoe/S.svg", "scale": 10},
                    "x": {"image": "shifttactoe/x.svg", "scale": 1},
                    "o": {"image": "shifttactoe/o.svg", "scale": 1}
                },
                "arrowWidth": 0.10
            }
        }
    }

def get_slide5(variant_id):
    piece_centers = [[25 * (i // 5 + i % 5 + 2), 25 * (i % 5 - i // 5 + 7)] for i in range(25)]
    arrow_centers = [
        [5, 130], [35, 160], [30, 105], [60, 135], [55, 80], [85, 110], [80, 55], [110, 85],
        [105, 30], [135, 60], [195, 30], [165, 60], [220, 55], [190, 85], [245, 80],
        [215, 110], [270, 105], [240, 135], [295, 130], [265, 160]
    ]
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [300, 300],
                "centers": piece_centers + arrow_centers,
                "foreground": "slide5/foreground5x5.svg",
                "charImages": {
                    "X": { "image": "general/blue_circle.svg", "scale": 35 }, 
                    "O": { "image": "general/red_circle.svg", "scale": 35 }
                },
                "arrowWidth": 5,
                "sounds": {"x": "general/remove.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_snake(variant_id):
    char_images = {c: {"image": f"snake/{c}.svg", "scale": 1.01} for c in '0123456789'}
    char_images = char_images | {c: {"image": f"snake/{c}.svg", "scale": 1} for c in 'ht'}
    centers = [[i % 4 + 0.5, i // 4 + 0.5] for i in range(16)]
    return {
        "defaultTheme": "slither",
        "themes": {
            "slither": {
                "space": [4, 4],
                "centers": centers + centers,
                "background": "snake/grid.svg",
                "charImages": char_images,
                "entitiesOverArrows": True,
                "sounds": {"x": "animals/snake.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_spinout(variant_id):
    alphabet_string = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    tile_scale = 0.625
    arrow_scale = 1
    tile_images = [
        {"image" : "spinout/Spinout Tile Left.svg", "scale": tile_scale},  
        {"image" : "spinout/Spinout Tile Up.svg", "scale": tile_scale},  
        {"image" : "spinout/Spinout Tile Right.svg", "scale": tile_scale},  
        {"image" : "spinout/Spinout Tile Down.svg", "scale": tile_scale}  
    ]
    autogui_dict = {alphabet_string[i] : tile_images[i % 4] for i in range(16)}
    autogui_dict.update({
        "Q" : {"image" : "spinout/Spinout Tile Flat Left.svg", "scale": tile_scale},  
        "R" : {"image" : "spinout/Spinout Tile Flat Up.svg", "scale": tile_scale},  
        "S" : {"image" : "spinout/Spinout Tile Flat Right.svg", "scale": tile_scale},  
        "T" : {"image" : "spinout/Spinout Tile Flat Down.svg", "scale": tile_scale},
        "c": {"image" : "spinout/clockwise.svg", "scale": arrow_scale},
        "w": {"image" : "spinout/counterclockwise.svg", "scale": arrow_scale}
    })
    arrow_scale = 0.5
    return {
        "defaultTheme": "red",
        "themes": {
            "red": {
                "space": [6, 2],
                "centers": [[x * 0.5 + 0.25, 1] for x in range(13)] + [[3.85,0.6], [3.85,1.3],],
                "background": "spinout/Spinout_Track.svg",
                "charImages": autogui_dict,
                "arrowWidth" : 0.03,
                "lineWidth" : 0.2,
                "entitiesOverArrows": False,
                "sounds": {"s": "spinout/Spinout Slide.mp3",
                           "r": "spinout/Spinout Rotate.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }
def get_solitaire_chess(variant_id):
    pieces = {"K", "Q", "R", "B", "N", "P"}
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [4, 4],
                "arrowWidth": 0.1,
                "background": f"solitairechess/board4x4.svg",
                "centers": [[i % 4 + 0.5, i // 4 + 0.5] for i in range(16)],
                "charImages": {
                    p: {"image": f"solitairechess/{p}.svg", "scale": 1} for p in pieces
                },
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_squaredance(variant_id):
    scale = 9.9375
    entity_ctrs = [[5.09375 + (i % 4 * scale), 5.09375 + (i // 4 * scale)] for i in range(16)]
    up_button_ctrs = [[x - 2, y] for x, y in entity_ctrs]
    down_button_ctrs = [[x + 2, y] for x, y in entity_ctrs]
    char_images = {c: {"image": f"squaredance/{c if c.isupper() else c+c}.svg", "scale": scale} for c in 'UuDdWXYZ'} |\
          {c: {"image": f"squaredance/{c}.svg", "scale": 4} for c in 'qrst'}
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [40, 40],
                "centers": entity_ctrs + up_button_ctrs + down_button_ctrs,
                "background": "squaredance/background.svg",
                "foreground": "squaredance/foreground.svg",
                "charImages": char_images,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_squirrels_go_nuts(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [400, 400],  # board dimensions; should match background svg
                "centers": [
                    [55, 55], [150, 55], [245, 55], [340, 55],
                    [55, 150], [150, 150], [245, 150], [340, 150],
                    [55, 245], [150, 245], [245, 245], [340, 245],
                    [55, 340], [150, 340], [245, 340], [340, 340]
                ],
                "background": "squirrels/board.svg",
                "charImages": {
                    "H": {"image": "squirrels/hole.svg", "scale": 120},
                    "A": {"image": "squirrels/acorn.svg", "scale": 80},
                    "5": {"image": "squirrels/acorn.svg", "scale": 80},
                    "6": {"image": "squirrels/acorn.svg", "scale": 80},
                    "7": {"image": "squirrels/acorn.svg", "scale": 80},
                    "8": {"image": "squirrels/acorn.svg", "scale": 80},
                    "9": {"image": "squirrels/acorn.svg", "scale": 80},
                    "L": {"image": "squirrels/squirrel_left.svg", "scale": 325},
                    "l": {"image": "squirrels/squirrel_empty.svg", "scale": 120},
                    "4": {"image": "squirrels/squirrel_acorn.svg", "scale": 120},
                    "X": {"image": "squirrels/flower.svg", "scale": 200},
                    "R": {"image": "squirrels/squirrel_right.svg", "scale": 325},
                    "r": {"image": "squirrels/squirrel_empty.svg", "scale": 120},
                    "2": {"image": "squirrels/squirrel_acorn.svg", "scale": 120},
                    "T": {"image": "squirrels/squirrel_top.svg", "scale": 325},
                    "t": {"image": "squirrels/squirrel_empty.svg", "scale": 120},
                    "1": {"image": "squirrels/squirrel_acorn.svg", "scale": 120},
                    "B": {"image": "squirrels/squirrel_bottom.svg", "scale": 325},
                    "b": {"image": "squirrels/squirrel_empty.svg", "scale": 120},
                    "3": {"image": "squirrels/squirrel_acorn.svg", "scale": 120},
                },
                "arrowWidth": 5,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides",
            }
        }
    }

def get_stormyseas(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [220, 160],
                #first 35 centers will be for centering the waves if applicable; next 35 will be possible boat centers; the last one is a special center for win condition (arriving into port)
                "centers": [[50, 30], [70, 30], [90, 30], [110, 30], [130, 30], [150, 30], [170, 30], [50, 50], [70, 50], [90, 50], [110, 50], [130, 50], [150, 50], [170, 50], [50, 70], [70, 70], [90, 70], [110, 70], [130, 70], [150, 70], [170, 70], [50, 90], [70, 90], [90, 90], [110, 90], [130, 90], [150, 90], [170, 90], [50, 110], [70, 110], [90, 110], [110, 110], [130, 110], [150, 110], [170, 110],
                            [50, 20], [70, 20], [90, 20], [110, 20], [130, 20], [150, 20], [170, 20], [50, 40], [70, 40], [90, 40], [110, 40], [130, 40], [150, 40], [170, 40], [50, 60], [70, 60], [90, 60], [110, 60], [130, 60], [150, 60], [170, 60], [50, 80], [70, 80], [90, 80], [110, 80], [130, 80], [150, 80], [170, 80], [50, 100], [70, 100], [90, 100], [110, 100], [130, 100], [150, 100], [170, 100], [50, 110], [70, 110], [90, 110], [110, 110], [130, 110], [150, 110], [170, 110],
                            [110, 140]
                        ],
                "background": "stormyseas/fullboard.svg",
                "charImages": {
                    "W": {"image":"stormyseas/wave.svg", "scale": "20"},
                    "P": {"image":"stormyseas/purpleboat.svg", "scale": "30"},
                    "R": {"image":"stormyseas/redboat.svg", "scale": "30"},
                },
                "arrowWidth": 2,
                "sounds": {"x": "general/remove.mp3"},
                "animationType": "entityFade",
            }
        }
    }


def get_tactix(variant_id):
    centers = [[i % 4 + 0.5, i // 4 + 0.5] for i in range(16)]
    centers += [
        [0.05, 0.08], [1.95, 0.08], [1.05, 0.4], [2.95, 0.4], [2.05, 0.08], [3.95, 0.08],
        [0.05, 0.16], [2.95, 0.16], [1.05, 0.32], [3.95, 0.32], [0.05, 0.24], [3.95, 0.24],
        [0.05, 1.08], [1.95, 1.08], [1.05, 1.4], [2.95, 1.4], [2.05, 1.08], [3.95, 1.08],
        [0.05, 1.16], [2.95, 1.16], [1.05, 1.32], [3.95, 1.32], [0.05, 1.24], [3.95, 1.24],
        [0.05, 2.08], [1.95, 2.08], [1.05, 2.4], [2.95, 2.4], [2.05, 2.08], [3.95, 2.08],
        [0.05, 2.16], [2.95, 2.16], [1.05, 2.32], [3.95, 2.32], [0.05, 2.24], [3.95, 2.24],
        [0.05, 3.08], [1.95, 3.08], [1.05, 3.4], [2.95, 3.4], [2.05, 3.08], [3.95, 3.08],
        [0.05, 3.16], [2.95, 3.16], [1.05, 3.32], [3.95, 3.32], [0.05, 3.24], [3.95, 3.24],
        [0.08, 0.05], [0.08, 1.95], [0.4, 1.05], [0.4, 2.95], [0.08, 2.05], [0.08, 3.95],
        [0.16, 0.05], [0.16, 2.95], [0.32, 1.05], [0.32, 3.95], [0.24, 0.05], [0.24, 3.95],
        [1.08, 0.05], [1.08, 1.95], [1.4, 1.05], [1.4, 2.95], [1.08, 2.05], [1.08, 3.95],
        [1.16, 0.05], [1.16, 2.95], [1.32, 1.05], [1.32, 3.95], [1.24, 0.05], [1.24, 3.95],
        [2.08, 0.05], [2.08, 1.95], [2.4, 1.05], [2.4, 2.95], [2.08, 2.05], [2.08, 3.95],
        [2.16, 0.05], [2.16, 2.95], [2.32, 1.05], [2.32, 3.95], [2.24, 0.05], [2.24, 3.95],
        [3.08, 0.05], [3.08, 1.95], [3.4, 1.05], [3.4, 2.95], [3.08, 2.05], [3.08, 3.95],
        [3.16, 0.05], [3.16, 2.95], [3.32, 1.05], [3.32, 3.95], [3.24, 0.05], [3.24, 3.95]
    ]
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [4, 4],
                "centers": centers,
                "background": "tactix/grid.svg",
                "charImages": {
                    "O": {"image": "tactix/o.svg", "scale": 1}
                },
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_tantfant(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [100, 100],
                "centers": [[i % 3 * 40 + 10, i // 3 * 40 + 10] for i in range(9)],
                "background": "tantfant/board.svg",
                "charImages": {
                    "X": {"image": "general/blackpiece.svg", "scale": 15},
                    "O": {"image": "general/whitepiece.svg", "scale": 15}
                },
                "circleButtonRadius": 6.5,
                "arrowWidth": 4,
                "entitiesOverArrows": True,
                "sounds": {
                    "y": "general/slide.mp3"
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_tantrix(variant_id):
    """
    50 -->
    28.5
    """

    dx = 50
    dy = 28.875
    curr_y = 146
    centers = []
    c = 0
    for y in range(21):
        if y % 2 == 0:
            curr_x = 150
        else:
            curr_x = 200
        for x in range(6 - (y % 2)):
            c += 1
            centers.append([curr_x + x * 2 * dx, curr_y])
        curr_y += dy

    centers.append([745, 275])
    centers.append([800, 261.5])
    centers.append([745, 345])
    centers.append([800, 331.5])
    centers.append([745, 415])
    centers.append([800, 401.5])

    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [825, 825],
                "centers": centers,
                "background": f"tantrix/board.svg",
                "charImages": {
                    "A" : {"image": f"tantrix/0_1.svg", "scale": 66.25},
                    "B" : {"image": f"tantrix/0_2.svg", "scale": 66.25},
                    "C" : {"image": f"tantrix/0_3.svg", "scale": 66.25},
                    "D" : {"image": f"tantrix/0_4.svg", "scale": 66.25},
                    "E" : {"image": f"tantrix/0_5.svg", "scale": 66.25},
                    "F" : {"image": f"tantrix/1_2.svg", "scale": 66.25},
                    "G" : {"image": f"tantrix/1_3.svg", "scale": 66.25},
                    "H" : {"image": f"tantrix/1_4.svg", "scale": 66.25},
                    "I" : {"image": f"tantrix/1_5.svg", "scale": 66.25},
                    "J" : {"image": f"tantrix/2_3.svg", "scale": 66.25},
                    "K" : {"image": f"tantrix/2_4.svg", "scale": 66.25},
                    "L" : {"image": f"tantrix/2_5.svg", "scale": 66.25},
                    "M" : {"image": f"tantrix/3_4.svg", "scale": 66.25},
                    "N" : {"image": f"tantrix/3_5.svg", "scale": 66.25},
                    "O" : {"image": f"tantrix/4_5.svg", "scale": 66.25},
                    "P" : {"image": f"tantrix/Sharp_Curve_Faded.svg", "scale": 66.25},
                    "Q" : {"image": f"tantrix/Soft_Curve_Faded.svg", "scale": 66.25},
                    "R" : {"image": f"tantrix/Straight_Faded.svg", "scale": 66.25},
                    "0" : {"image": f"tantrix/Num_0.svg", "scale": 400.00},
                    "1" : {"image": f"tantrix/Num_1.svg", "scale": 400.00},
                    "2" : {"image": f"tantrix/Num_2.svg", "scale": 400.00},
                    "3" : {"image": f"tantrix/Num_3.svg", "scale": 400.00},
                    "4" : {"image": f"tantrix/Num_4.svg", "scale": 400.00},
                    "5" : {"image": f"tantrix/Num_5.svg", "scale": 400.00},
                    "6" : {"image": f"tantrix/Num_6.svg", "scale": 400.00},
                    "7" : {"image": f"tantrix/Num_7.svg", "scale": 400.00},
                    "8" : {"image": f"tantrix/Num_8.svg", "scale": 400.00},
                    "9" : {"image": f"tantrix/Num_9.svg", "scale": 400.00},
                },
                "lineWidth": 0.5,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "entityFade"
            }
        }
    }

def get_teeko(variant_id):
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [600, 600],
                "centers": [[i * 100, j * 100] for j in range(1, 6) for i in range(1, 6)],
                "background": "teeko/board.svg",
                "charImages": {
                    "X": {"image": "teeko/x.svg", "scale": 80},
                    "O": {"image": "teeko/o.svg", "scale": 80},
                },
                "arrowWidth": 7,
                "sounds": {
                    "x": "general/slide.mp3",
                    "y": "general/place.mp3",
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_tictactwo(variant_id):
    # 25 piece centers, 9 grid centers, 1 center for "Move grid button", 3 multipart move chars
    centers = [[i % 5 * 20 + 12, i // 5 * 20 + 12] for i in range(25)]
    centers += [[i % 3 * 20 + 32, i // 3 * 20 + 32] for i in range(9)]
    centers += [[52, 112]] + [[-999, -999]] * 3
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [104, 124],
                "centers": centers,
                "background": "tictactwo/background.svg",
                "charImages": {
                    "X": {"image": "tictactwo/X.svg", "scale": 16}, 
                    "O": {"image": "tictactwo/O.svg", "scale": 16},
                    "G": {"image": "tictactwo/tttgrid.svg", "scale": 56},
                    "Z": {"image": "tictactwo/g.svg", "scale": 15},
                    "T": {"image": "tictactwo/t.svg", "scale": 80},
                    "h": {"image": "general/basichitbox.svg", "scale": 16}
                },
                "arrowWidth": 2,
                "sounds": {
                    "x": "general/place.mp3",
                    "y": "general/remove.mp3",
                    "z": "general/slide.mp3"
                },
                "animationType": "simpleSlides",
                "defaultAnimationWindow": [0, 35]
            }
        }
    }

def get_toadsandfrogspuzzle(variant_id):
    board_length = int(variant_id) + 1
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [board_length, 3],
                "centers": [[i + 0.5, 2] for i in range(board_length)],
                "background": f"toadsandfrogs/pond{variant_id}.svg",
                "charImages": {
                    "x": {"image": "toadsandfrogs/bluefrog.svg", "scale": 0.9},
                    "o": {"image": "toadsandfrogs/redfrog.svg", "scale": 0.9},
                    "h": {"image": "general/basichitbox.svg", "scale": 0.9}
                },
                "sounds": {"x": "animals/frog.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_tootandotto(variant_id):
    def tootandotto_iadata(cols):
        pieces = {"T": "T", "t": "tt", "O": "O", "o": "oo"}
        centers = [[i % cols * 10 + 35, 65 - 10 * (i // cols)] for i in range(cols * 4)]
        pieces_left_xcoords = (5, 15, 85 + 10 * (cols - 4), 95 + 10 * (cols - 4))
        centers += [[j, 65 - 10 * i] for j in pieces_left_xcoords for i in range(cols)]
        centers += [[i % cols * 10 + 35, i // cols * 10 + 5] for i in range(cols * 2)]
        return {
            "defaultTheme": "dan",
            "themes": {
                "dan": {
                    "space": [100 + 10 * (cols - 4), 70],
                    "centers": centers,
                    "background": f"tootandotto/background{cols}.svg",
                    "foreground": f"tootandotto/foreground{cols}.svg",
                    "charImages": {
                        c: {"image": f"tootandotto/{pieces[c]}.svg", "scale": 10} for c in pieces
                    },
                    "sounds": {"x": "general/remove.mp3"},
                    "animationType": "entityFade"
                }
            }
        }
    
    if variant_id in ("4", "5", "6"):
        return tootandotto_iadata(int(variant_id))
    return None

def get_topitop(variant_id):
    # The four building components, 3 placement move buttons, and 1 passturn button
    char_images = {
        c: {"image": f"topitop/{c}.svg", "scale": 1 if c.isupper() else 0.3} for c in "BRSLtuvw"
    } | {"P": {"image": "othello/P.svg", "scale": 0.5}}

    centers = []
    maincenters = [[i % 3 + 0.5, i // 3 + 0.5] for i in range(9)] # Centers of the 9 grid spaces
    for x, y in maincenters:
        # These are the centers of the building components in different scenarios.
        # For example, a bucket has different coordinates if it is not stacked on anything
        # vs. if it is stacked on a small sandpile vs. if stacked on both a small and large pile.
        # (1) Bucket if on ground, (2) bucket if on small, (3) bucket if on largesmall, 
        # (4) small if on ground, (5) small if on large, (6) large (can only be on ground)
        centers += [[x, y - 0.57], [x, y - 0.2], [x, y], [x, y - 0.37], [x, y], [x, y]]
    centers += [[-99, -99], [-99, -99]] # information about disallowedMove is hidden

    # Endpoints of arrow move buttons. There are a total of 40 different arrows that can point
    # from one square to an adjacent square. However, there are only 40 endpoints and not 80
    # because some arrows are just the reverse of each other. If the grid slots are numbered 0-8
    # in row-major order, then the first two coordinates here are the endpoints of the arrows
    # pointing from 0->1, then 0->3, then 0->4, then 1->2, 1->3, 1->4, 1->5, 2->4, 2->5, etc.
    # So the arrow endpoints are ordered by starting square are no instances in which you point
    # from a higher to a lower square e.g. we don't have 4->2 because we can just do 2->4.
    centers += [
        [0.77, 0.5], [1.23, 0.5], [0.5, 0.77], [0.5, 1.23], [0.8, 0.8], [1.2, 1.2], [1.77, 0.5],
        [2.23, 0.5], [1.2, 0.8], [0.8, 1.2], [1.5, 0.77], [1.5, 1.23], [1.8, 0.8], [2.2, 1.2],
        [2.2, 0.8], [1.8, 1.2], [2.5, 0.77], [2.5, 1.23], [0.77, 1.5], [1.23, 1.5], [0.5, 1.77],
        [0.5, 2.23], [0.8, 1.8], [1.2, 2.2], [1.77, 1.5], [2.23, 1.5], [1.2, 1.8], [0.8, 2.2],
        [1.5, 1.77], [1.5, 2.23], [1.8, 1.8], [2.2, 2.2], [2.2, 1.8], [1.8, 2.2], [2.5, 1.77],
        [2.5, 2.23], [0.77, 2.5], [1.23, 2.5], [1.77, 2.5], [2.23, 2.5]
    ]

    # Placement move buttons' centers form equilateral triangle at the center of each grid space
    s, m, o = 0.866025, 0.18, 0.04
    centers += [[x, y - m + o] for x, y in maincenters] # Bucket place button
    centers += [[x - m * s, y + m / 2 + o] for x, y in maincenters] # Small pile place button
    centers += [[x + m * s, y + m / 2 + o] for x, y in maincenters] # Large pile place button

    centers += [[1.5, 3.3]] # Pass turn button

    return {
        "defaultTheme": "beach",
        "themes": {
            "beach": {
                "space": [3, 4],
                "centers": centers,
                "background": "topitop/grid.svg",
                "charImages": char_images,
                "arrowWidth": 0.03,
                "sounds": {
                    "v": "general/remove.mp3",
                    "w": "general/place.mp3",
                    "x": "general/place.mp3",
                    "y": "general/place.mp3",
                    "z": "general/slide.mp3"
                },
                "animationType": "simpleSlides",
                "defaultAnimationWindow": [0, 54]
            }
        }
    }

def get_topspin(variant_id):
    if variant_id == '10_2': 
        return {
            "defaultTheme": "regular",
            "themes": {
                "regular": {
                    "space": [10, 8],
                    "centers": [[5.1, 1.8], [4.15, 3.65], [5.8, 3.65], [7.75, 3.65], [8.55, 5.15], [7.75, 6.65], [5.8, 6.65], [4.15, 6.65], [2.35, 6.65], [1.8, 5.15], [2.35, 3.65]],
                    "background": "topspin/revised_top_spin_board.svg",
                    "charImages": {
                        "a": {"image": "topspin/arrow_transparent.svg", "scale": 1.5},
                        "1": {"image": "topspin/1_custom.svg", "scale": 3.5},
                        "2": {"image": "topspin/2_custom.svg", "scale": 3.5},
                        "3": {"image": "topspin/3_custom.svg", "scale": 3.5},
                        "4": {"image": "topspin/4_custom.svg", "scale": 3.5},
                        "5": {"image": "topspin/5_custom.svg", "scale": 3.5},
                        "6": {"image": "topspin/6_custom.svg", "scale": 3.5},
                        "7": {"image": "topspin/7_custom.svg", "scale": 3.5},
                        "8": {"image": "topspin/8_custom.svg", "scale": 3.5},
                        "9": {"image": "topspin/9_custom.svg", "scale": 3.5},
                        "b": {"image": "topspin/0_custom.svg", "scale": 3.5},
                    },
                    "circleButtonRadius": 1,
                    "sounds": {"x": "general/slide.mp3"},
                    "animationType": "simpleSlides"
                }
            }
        }
    else: # 12_3 variant
        return {
            "defaultTheme": "regular",
            "themes": {
                "regular": {
                    "space": [10, 8],
                    "centers": [[4.8, 1.7], [3.8, 3.65], [5.2115, 3.65], [6.6, 3.65], [8.1, 3.65], [8.7, 5.15], [8.2, 6.65], [6.7, 6.65], [5.2, 6.65], [3.7, 6.65], [2.2, 6.65], [1.8, 5.15], [2.35, 3.65]],
                    "background": "topspin/12_3_topspin_board.svg",
                    "charImages": {
                        "a": {"image": "topspin/arrow_transparent.svg", "scale": 1.8},
                        "1": {"image": "topspin/1_custom.svg", "scale": 3.5},
                        "2": {"image": "topspin/2_custom.svg", "scale": 3.5},
                        "3": {"image": "topspin/3_custom.svg", "scale": 3.5},
                        "4": {"image": "topspin/4_custom.svg", "scale": 3.5},
                        "5": {"image": "topspin/5_custom.svg", "scale": 3.5},
                        "6": {"image": "topspin/6_custom.svg", "scale": 3.5},
                        "7": {"image": "topspin/7_custom.svg", "scale": 3.5},
                        "8": {"image": "topspin/8_custom.svg", "scale": 3.5},
                        "9": {"image": "topspin/9_custom.svg", "scale": 3.5},
                        "b": {"image": "topspin/0_custom.svg", "scale": 3.5},
                        "c": {"image": "topspin/11_custom.svg", "scale": 3.5},
                        "d": {"image": "topspin/12_custom.svg", "scale": 3.5}
                    },
                    "circleButtonRadius": 1,
                    "sounds": {"x": "general/slide.mp3"},
                    "animationType": "simpleSlides"
                } 
            }
        }

def get_tiltago(variant_id):
    pieces = [str(i) for i in range(1,6)] + ["B"]
    centers = [[4,1], [4,2.5], [1,4], [2.5,4], [4,4], [5.5, 4], [7,4], [4, 5.5], [4, 7]]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [8, 8],
                "centers": centers,
                "background": "tiltago/board_small.svg",
                "charImages": {
                    p: {"image": f"tiltago/{p}.svg", "scale": 1.5} for p in pieces
                },
                "arrowWidth": 0.3,
                "sounds": {"x": "general/place.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }

def get_tsoroyematatu(variant_id):
    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [84, 84],
                "centers": [[42, 10], [26, 42], [42, 42], [58, 42], [10, 74], [42, 74], [74, 74]],
                "background": "tsoroyematatu/board.svg",
                "charImages": {
                    "x": {"image": "general/whitepiece.svg", "scale": 15},
                    "o": {"image": "general/blackpiece.svg", "scale": 15}
                },
                "circleButtonRadius": 6.5,
                "arrowWidth": 4,
                "entitiesOverArrows": True,
                "sounds": {
                    "x": "general/place.mp3",
                    "y": "general/slide.mp3"
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_winkers(variant_id):
    centers = [[-45, -80],[0, -80],[45, -80],
                [-67.5, -40],[-22.5, -40],[22.5, -40],[67.5, -40],
                [-90, 0],[-45, 0],[0, 0],[45, 0],[90, 0],
                [-67.5, 40],[-22.5, 40],[22.5, 40],[67.5, 40],
                [-45, 80],[0, 80],[45, 80]]
    centers += [[i, 120] for i in range(-90, -30, 6)]
    centers += [[i, 120] for i in range(30, 90, 6)]
    centers += [[i, 160] for i in range(-90, -30, 6)]
    centers += [[i, 160] for i in range(30, 90, 6)]
    centers = [[value + 120 for value in sublist] for sublist in centers]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [240, 300],
                "centers": centers,
                "background": "winkers/background.svg",
                "charImages": {
                    "X": {"image": "winkers/X.svg", "scale": 50},
                    "O": {"image": "winkers/O.svg", "scale": 50},
                    "C": {"image": "winkers/C.svg", "scale": 50},
                },
                "sounds": {
                    "x": "general/slide.mp3",
                },
                "animationType": "simpleSlides"
            }
        }
    }

def get_y(variant_id):
    fg = "y/dim4.svg"
    ctrs = [[50, 15.7328], [37.875, 36.7339], [62.125, 36.7339], [25.75, 57.735], [50, 57.735],
            [74.25, 57.735], [13.625, 78.7361], [37.875, 78.7361], [62.125, 78.7361],
            [86.375, 78.7361]]
    scale = 25
    if variant_id == "dim5" or variant_id == "dim5-misere":
        fg = "y/dim5.svg"
        ctrs = [[50, 12.9326], [40.3, 29.7335], [59.7, 29.7335], [30.6, 46.5344], [50, 46.5344],
                [69.4, 46.5344], [20.9, 63.3353], [40.3, 63.3353], [59.7, 63.3353],
                [79.1, 63.3353], [11.2, 80.1362], [30.6, 80.1362], [50, 80.1362],
                [69.4, 80.1362], [88.8, 80.1362]]
        scale = 20

    return {
        "defaultTheme": "basic",
        "themes": {
            "basic": {
                "space": [100, 100],
                "centers": ctrs,
                "foreground": fg,
                "charImages": {
                    c: {"image": f"y/{c}.svg", "scale": scale} for c in "WBh"
                },
                "sounds": {"x": "general/place.mp3"},
                "animationType": "simpleSlides"
            }
        }
    }
                       
def get_yote(variant_id):
    pieces = {f'{c}': f'{c}' for c in range(10)}
    pieces |= {"B": "blackpiece", "W": "whitepiece"}
    def yote_iadata(rows, cols):
        return {
            "defaultTheme": "regular",
            "themes": {
                "regular": {
                    "background": f"yote/grid{rows}x{cols}.svg",
                    "centers": [[i % cols * 10 + 5, i // cols * 10 + 15] for i in range(rows * cols)],
                    "charImages": {
                        p: {"image": f"general/{pieces[p]}.svg", "scale": 9} for p in pieces
                    }
                }
            }
        }
    
    rows, cols = int(variant_id[0]), int(variant_id[-1])
    data = yote_iadata(rows, cols)
    data_regular = data["themes"]["regular"]
    
    if variant_id == "3x3":
        data_regular["space"] = [30, 40]
        data_regular["centers"] = data_regular["centers"] + [[5, 5], [25, 5]]
    elif variant_id == "3x4":
        data_regular["space"] = [40, 40]
        data_regular["centers"] = data_regular["centers"] + [[5, 5], [35, 5]]
    elif variant_id == "4x4":
        data_regular["space"] = [40, 50]
        data_regular["centers"] = data_regular["centers"] + [[5, 5], [35, 5]]
    return data


def get_onitama(variant_id):
    cols = 4 if variant_id == "4x4" else 3
    board_width = 12 * cols
    # Centers must match GamesmanClassic's monitama.c: board squares row-major from the top, then the top player's
    # two cards and waiting card, then the bottom player's two cards and waiting card.
    square_centers = [[6 + 12 * (i % cols), 6 + 12 * (i // cols)] for i in range(4 * cols)]
    left, right = board_width + 10, board_width + 26
    card_centers = [[left, 8], [right, 8], [left, 24], [left, 40], [right, 40], [right, 24]]

    cards = {"h": "horse", "g": "goose", "e": "elephant", "n": "mantis", "r": "rat"}
    card_images = {}
    for char, card in cards.items():
        card_images[char] = {"image": f"onitama/cards/{card}.svg", "scale": 11.5}
        card_images[char.upper()] = {"image": f"onitama/cards/{card}-flipped.svg", "scale": 11.5}

    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [board_width + 36, 48],
                "centers": square_centers + card_centers,
                "background": f"onitama/{cols}x4_board.svg",
                "charImages": {
                    "p": {"image": "onitama/bluepawn.svg", "scale": 10},
                    "m": {"image": "onitama/blueking.svg", "scale": 10},
                    "P": {"image": "onitama/redpawn.svg", "scale": 10},
                    "M": {"image": "onitama/redking.svg", "scale": 10},
                    "s": {"image": "onitama/selected.svg", "scale": 11.5},
                    # Turn arrows, drawn in the empty waiting slot.
                    "d": {"image": "onitama/arrow-down.svg", "scale": 9},
                    "u": {"image": "onitama/arrow-up.svg", "scale": 9},
                    **card_images,
                },
                "arrowWidth": 1.5,
                "selectionFrame": "s",
                "circleButtonRadius": 2,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlides",
            }
        }
    }


def get_orbito(variant_id):
    data = {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [8, 8],
                "centers": [[1, 1], [3, 1], [5, 1], [7, 1], [1, 3], [3, 3], [5, 3], [7, 3], [1, 5], [3, 5], [5, 5], [7, 5], [1, 7], [3, 7], [5, 7], [7, 7]],
                "background": "orbito/orbito_board.svg",
                "charImages": {
                    "B": {"image": "general/blackpiece.svg", "scale": 1.5},
                    "W": {"image": "general/whitepiece.svg", "scale": 1.5},
                },
                "circleButtonRadius": 0.25,
                "entitiesOverArrows": True,
                "sounds": {"x": "general/slide.mp3"},
                "animationType": "simpleSlide",
            }
        }
    }

    if variant_id == "inner-sq-clockwise" or variant_id == "diagonal-and-rotation":
        data["themes"]["regular"]["background"] = "orbito/orbito_board_reversed.svg"

    return data

def get_sokoban(variant_id):

    match variant_id:
        case '1':
            cols = 8
            rows = 9
        case '2':
            cols = 8
            rows = 8
        case '3':
            cols = 11
            rows = 10
        case '4':
            cols = 9
            rows = 9
        case '5':
            cols = 23
            rows = 12
        case '6':
            cols = 9
            rows = 8
        case '7':
            cols = 6
            rows = 7
        case '8':
            cols = 9
            rows = 8
        case '9':
            cols = 9
            rows = 8
        case '10':
            cols = 7
            rows = 7
        case '11':
            cols = 11
            rows = 9
        case _:
            cols = 0
            rows = 0
            
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [cols, rows], 
                "centers": [[(i % cols) + 0.5, (i // cols) + 0.5] for i in range(rows * cols)],
                "charImages": {
                    "W": {"image": f"sokoban/sokoban_wall.svg", "scale": 1},
                    "p": {"image": f"sokoban/sokoban_player.svg", "scale": 1},
                    "G": {"image": f"sokoban/sokoban_goal.svg", "scale": 1},
                    "b": {"image": f"sokoban/sokoban_box.svg", "scale": 1},
                    "P": {"image": f"sokoban/sokoban_player_on_goal.svg", "scale": 1},
                    "g": {"image": f"sokoban/sokoban_box_on_goal.svg", "scale": 1},
                    "t": {"image": f"sokoban/sokoban_tile.svg", "scale": 1},
                },
                "sounds": {"y": "general/slide.mp3"},
                "animationType": "simpleSlide",
                "arrowWidth": 0.15, 
            }
        }
    }



def get_rota(variant_id):
    centers = [
        [50.5025, 50.5025],   [100, 30],  [149.4975, 50.5025],    # 0 1 2
        [30, 100],            [100, 100], [170, 100],             # 3 4 5
        [50.5025, 149.4975],  [100, 170], [149.4975, 149.4975],   # 6 7 8
    ]
    return {
        "defaultTheme": "regular",
        "themes": {
            "regular": {
                "space": [200, 200],
                "background": "rota/background.svg",
                "centers": centers,
                "charImages": {
                    "X": {"image": "general/bluepiece.svg", "scale": 25},
                    "O": {"image": "general/redpiece.svg", "scale": 25},
                },
                "arrowWidth": 2.5,
                "sounds": {
                    "x": "general/place.mp3",
                },
                "animationType": "simpleSlides",
            }
        }
    }

"""
===== STEP 2 ===== 
Add your function to the image_autogui_data_funcs dict in alphabetical order by game_id.
"""

image_autogui_data_funcs = {
    "0to10by1or2": get_0to10by1or2,
    "1dchess": get_1dchess,
    "3spot": get_3spot,
    "4squaretictactoe": get_4squaretictactoe,
    "abrobad": get_abrobad,
    "achi": get_achi,
    "adugo": get_adugo,
    "allqueenschess": get_allqueenschess,
    "baghchal": get_baghchal,
    "beeline": get_beeline,
    "boop": get_boop,
    "bishoppuzzle": get_bishoppuzzle,
    "breakthrough": get_breakthrough,
    "bug": get_bug,
    "change": get_change,
    "chess": get_chess,
    "chinesecheckers": get_chinesecheckers,
    "chinesechess": get_chinesechess,
    "chipschallenge": get_chipschallenge,
    "chomp": get_chomp,
    "chopsticks": get_chopsticks,
    "clobber": get_clobber,
    "clusterfuss": get_clusterfuss,
    "clocksolitaire": get_clock_solitaire,
    "connect4": get_connect4,
    "connect4twist": get_connect4twist,
    "chungtoi": get_chungtoi,
    "dao": get_dao,
    "dawsonschess": get_dawsonschess,
    "dinododgem": get_dinododgem,
    "dodgem": get_dodgem,
    "domineering": get_domineering,
    "dragonsandswans": get_dragonsandswans,
    "dshogi": get_dshogi,
    "euclidsgame": get_euclidsgame,
    "expantix": get_expantix,
    "fivefieldkono": get_fivefieldkono,
    "fjords": get_fjords,
    "flowfree": get_flowfree,
    "fourfieldkono": get_fourfieldkono,
    "forestfox": get_forestfox,
    "foxandhounds": get_foxandhounds,
    "ghost": get_ghost,
    "gobbletgobblers": get_gobblet_gobblers,
    "graphgame": get_graphgame,
    "towersofhanoi": get_towersofhanoi,
    "hadron": get_hadron,
    "hareandhounds": get_hareandhounds,
    "hashi":get_hashi,
    "hexapawn": get_hexapawn,
    "hobaggonu": get_hobaggonu,
    "horses": get_horses,
    "jan": get_jan,
    "jenga": get_jenga,
    "joust": get_joust,
    "kaninariebi": get_kaninariebi,
    "kayles": get_kayles,
    "kaooa": get_kaooa, 
    "klotski": get_klotski,
    "konane": get_konane,
    "legrec": get_legrec,
    "lewthwaitesgame": get_lewthwaitesgame,
    "lgame": get_lgame,
    "lightsout": get_lightsout,
    "lite3": get_lite3,
    "lunarlockout": get_lunarlockout,
    "marblecircuit": get_marblecircuit,
    "mutorere": get_mutorere,
    "neutreeko": get_neutreeko,
    "neutron": get_neutron,
    "nim": get_nim,
    "ninemensmorris": get_ninemensmorris,
    "notakto": get_notakto,
    "npuzzle": get_npuzzle,
    "eightball": get_eightball,
    "nqueens": get_nqueens,
    "nutictactoe": get_nutictactoe,
    "oddoreven": get_oddoreven,
    "onitama": get_onitama,
    "orbito" : get_orbito, 
    "othello": get_othello,
    "pancakes": get_pancakes,
    "pegsolitaire": get_pegsolitaire,
    "dorvoncag": get_dorvoncag,
    "ponghauki": get_ponghauki,
    "quickchess": get_quickchess,
    "quickcross": get_quickcross,
    "quixo": get_quixo,
    "rota" : get_rota,
    "rubikscube": get_rubikscube,
    "rubiksmagic": get_rubiksmagic,
    "rushhour": get_rushhour,
    "sevenpennies": get_sevenpennies,
    "shifttactoe": get_shifttactoe,
    "slide5": get_slide5,
    "snake": get_snake,
    "snakestale": get_snakestale,
    'sokoban': get_sokoban,
    "solitairechess": get_solitaire_chess,
    "spinout": get_spinout,
    "squaredance": get_squaredance,
    "squirrels": get_squirrels_go_nuts,
    "stormyseas": get_stormyseas,
    "tactix": get_tactix,
    "tantfant": get_tantfant,
    "tantrix": get_tantrix,
    "teeko": get_teeko,
    "tictactwo": get_tictactwo,
    "tiltago": get_tiltago,
    "toadsandfrogspuzzle": get_toadsandfrogspuzzle,
    "tootandotto": get_tootandotto,
    "topitop": get_topitop,
    "topspin": get_topspin,
    "tsoroyematatu": get_tsoroyematatu,
    "winkers": get_winkers,
    "y": get_y,
    "yote": get_yote
}

def get_image_autogui_data(game_id, variant_id):
    if game_id in image_autogui_data_funcs:
        return image_autogui_data_funcs[game_id](variant_id)
    return None
