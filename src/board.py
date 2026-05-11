from typing import List, Tuple, Dict, Literal
from copy import deepcopy

Position = Tuple[int, int]
Path = List[Position]
Color = Literal['blue', 'yellow']

Cell = Dict[str, any]


class Board:
    def __init__(self, size: Tuple[int, int] = (6, 8)):
        self.size = size
        self.grid: List[List[str]] = [['' for _ in range(size[1])] for _ in range(size[0])]
        self.highlighted: List[List[bool]] = [[False for _ in range(size[1])] for _ in range(size[0])]
        self.highlight_colors: List[List[Color | None]] = [[None for _ in range(size[1])] for _ in range(size[1])]
    
    def place_letter(self, row: int, col: int, letter: str) -> None:
        if 0 <= row < self.size[0] and 0 <= col < self.size[1]:
            self.grid[row][col] = letter
    
    def get_cell(self, row: int, col: int) -> str:
        if 0 <= row < self.size[0] and 0 <= col < self.size[1]:
            return self.grid[row][col]
        return ''
    
    def is_adjacent(self, pos1: Position, pos2: Position) -> bool:
        r1, c1 = pos1
        r2, c2 = pos2
        if r1 == r2 and c1 == c2:
            return False
        return abs(r1 - r2) <= 1 and abs(c1 - c2) <= 1
    
    def get_neighbors(self, row: int, col: int) -> List[Position]:
        neighbors = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = row + dr, col + dc
                if 0 <= nr < self.size[0] and 0 <= nc < self.size[1]:
                    neighbors.append((nr, nc))
        return neighbors
    
    def clear_highlight(self) -> None:
        for row in range(self.size[0]):
            for col in range(self.size[1]):
                self.highlighted[row][col] = False
                self.highlight_colors[row][col] = None
    
    def highlight_path(self, path: Path, color: Color) -> None:
        for pos in path:
            row, col = pos
            self.highlighted[row][col] = True
            self.highlight_colors[row][col] = color
