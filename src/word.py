from typing import List, Tuple, Optional
from board import Board

Position = Tuple[int, int]
Path = List[Position]


def validate_path(board: Board, path: Path) -> bool:
    if not path:
        return True
    
    if len(path) < 2:
        return True
    
    seen = set()
    for pos in path:
        if pos in seen:
            return False
        seen.add(pos)
        
        row, col = pos
        if not (0 <= row < board.size[0] and 0 <= col < board.size[1]):
            return False
    
    for i in range(len(path) - 1):
        if not board.is_adjacent(path[i], path[i + 1]):
            return False
    
    return True


def path_to_word(board: Board, path: Path) -> str:
    return ''.join(board.get_cell(pos[0], pos[1]) for pos in path)


def _dfs_paths(
    board: Board,
    word: str,
    row: int,
    col: int,
    path: Path,
    visited: set,
    all_paths: List[Path]
) -> None:
    if not word:
        all_paths.append(path[:])
        return
    
    if (row, col) in visited:
        return
    
    cell_letter = board.get_cell(row, col)
    if cell_letter != word[0]:
        return
    
    visited.add((row, col))
    path.append((row, col))
    
    if len(word) == 1:
        all_paths.append(path[:])
    else:
        neighbors = board.get_neighbors(row, col)
        for nr, nc in neighbors:
            _dfs_paths(board, word[1:], nr, nc, path, visited, all_paths)
    
    path.pop()
    visited.remove((row, col))


def find_all_paths(board: Board, word: str) -> List[Path]:
    all_paths = []
    
    for row in range(board.size[0]):
        for col in range(board.size[1]):
            if board.get_cell(row, col) == word[0]:
                _dfs_paths(board, word, row, col, [], set(), all_paths)
    
    return all_paths
