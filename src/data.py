import random
from typing import List

THEME_WORDS = {
    "SPHERE": ["SPHERE", "SHEER", "HERE", "HERS", "ERS", "HE", "ER", "RE"],
    "GAS": ["GAS", "AS", "SA"],
    "CIRCLE": ["CIRCLE", "CERIC", "LICE", "ERIC", "CIRE", "IRE", "ECI"],
    "SQUARE": ["SQUARE", "QUARTS", "QUART", "RATS", "RAT", "ARTS", "ART", "TAR", "SAT"],
    "TRIANGLE": ["TRIANGLE", "TRIAGE", "TANGER", "TRAIL", "GRAIN", "RANGE", "ANGLE", "TRIAD", "GRANT"],
    "PENTAGON": ["PENTAGON", "PENTAG", "PENT", "PATE", "GATE", "GANG", "PEN", "TAP", "GAP"],
    "OCTAGON": ["OCTAGON", "OCTAG", "OCTA", "TOAST", "CAT", "TOA", "ACT"],
    "HEXAGON": ["HEXAGON", "HEXAG", "HEXA", "EXACT", "CAT", "HEX", "AXE"],
    "RECTANGLE": ["RECTANGLE", "RECTAL", "REAL", "RENT", "RATE", "READ", "TEAL", "CREAT", "TEAR"],
    "RHOMBUS": ["RHOMBUS", "RHOMB", "HOMES", "HOME", "MOBS", "MOB", "SOB"],
    "PARALLELOGRAM": ["PARALLELOGRAM", "PARALLEL", "PARAGRAPH", "PAROLE", "PARROT", "PART"],
    "TRAPEZOID": ["TRAPEZOID", "TRAPEZ", "TRAPE", "TROPE", "TRIO", "TIRE", "TORE", "RODE"],
    "PYRAMID": ["PYRAMID", "PYRAM", "PARADE", "PARAM", "PAIR", "PARD", "PRAY"],
    "CUBE": ["CUBE", "CUB", "BUE", "BUC", "UCE"],
    "CRYSTAL": ["CRYSTAL", "CRYST", "CYST", "SLAT", "STAR", "CRAB", "CRAY"],
}

LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def get_theme_words(theme: str) -> List[str]:
    theme_upper = theme.upper()
    if theme_upper in THEME_WORDS:
        return THEME_WORDS[theme_upper]
    return THEME_WORDS["SPHERE"]


def select_spangram(theme_words: List[str]) -> str:
    return theme_words[0] if theme_words else ""


def generate_letter() -> str:
    return random.choice(LETTERS)


def generate_board(theme_words: List[str], spangram: str) -> 'Board':
    from board import Board

    board = Board(size=(6, 8))

    all_words = [spangram] + theme_words

    placed_cells = set()

    for word in all_words:
        placed = False

        directions = [
            (0, 1), (1, 0), (0, -1), (-1, 0),
            (1, 1), (1, -1), (-1, 1), (-1, -1)
        ]

        for _ in range(100):
            dir_idx = random.randint(0, len(directions) - 1)
            dr, dc = directions[dir_idx]

            start_row = random.randint(0, 5)
            start_col = random.randint(0, 7)

            if _can_place_word(board, word, start_row, start_col, dr, dc, placed_cells):
                _place_word(board, word, start_row, start_col, dr, dc, placed_cells)
                placed = True
                break

    for row in range(6):
        for col in range(8):
            if board.get_cell(row, col) == '':
                board.place_letter(row, col, generate_letter())

    return board


def _can_place_word(board: 'Board', word: str, start_row: int, start_col: int, dr: int, dc: int, placed_cells: set) -> bool:
    row, col = start_row, start_col
    cells = []
    for i in range(len(word)):
        if not (0 <= row < 6 and 0 <= col < 8):
            return False
        if (row, col) in placed_cells and board.get_cell(row, col) != word[i]:
            return False
        cells.append((row, col))
        row += dr
        col += dc
    return True


def _place_word(board: 'Board', word: str, start_row: int, start_col: int, dr: int, dc: int, placed_cells: set) -> None:
    row, col = start_row, start_col
    for i in range(len(word)):
        board.place_letter(row, col, word[i])
        placed_cells.add((row, col))
        row += dr
        col += dc
