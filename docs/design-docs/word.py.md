# design-docs/word.py

## Overview
The `word.py` module provides word finding and path validation functionality for the Strands puzzle.

## Components

### `validate_path(board, path) -> bool`
Validates a path through the board. Checks:
- No duplicate cells in path
- All cells are within board boundaries
- Each consecutive pair of cells is adjacent (8 directions)

### `path_to_word(board, path) -> str`
Converts a path of (row, col) coordinates to the string word by concatenating letters from each cell.

### `find_all_paths(board, word) -> List[Path]`
Finds all valid paths through the board that spell the given word using depth-first search (DFS). The algorithm:
1. Iterates through all board positions
2. For each position matching the first letter, initiates DFS
3. DFS explores all 8 directions, tracking visited cells
4. Returns all complete paths that spell the target word

## Design Decisions

- **DFS approach**: Allows words to change direction mid-word (key Strands rule)
- **No path length limit**: Words can be any length within board bounds
- **Returns all paths**: Multiple paths may spell the same word (e.g., different routes)

## Constraints

- Requires `Board` class from `board.py` for grid access
- 6x8 board size assumed via Board.size tuple
