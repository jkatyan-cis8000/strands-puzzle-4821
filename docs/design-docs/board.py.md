# design-docs/board.py

## Overview
The `board.py` module provides the `Board` class for managing the 6x8 Strands puzzle grid.

## Components

### `Board` class
Manages grid state, highlighting, and path operations.

#### Constructor: `__init__(size=(6, 8))`
Initializes a 6x8 grid with empty cells. Sets up parallel arrays for:
- `grid`: Character storage
- `highlighted`: Boolean flags for highlighted cells
- `highlight_colors`: Color mapping ('blue', 'yellow', 'default')

#### `place_letter(row, col, letter) -> bool`
Places a letter at the given position. Returns False if out of bounds.

#### `get_cell(row, col) -> str`
Returns the letter at the specified position.

#### `is_adjacent(pos1, pos2) -> bool`
Checks if two positions are adjacent (8-directional: N, NE, E, SE, S, SW, W, NW).

#### `get_neighbors(row, col) -> List[Position]`
Returns all valid neighboring positions (within bounds).

#### `highlight_path(path, color='blue') -> bool`
Highlights a path of cells with the specified color:
- `color='blue'`: Theme word
- `color='yellow'`: Spangram
- `color='default'`: Selection

#### `clear_highlight()`
Resets all cell highlights.

#### `is_complete() -> bool`
Returns True when the board is completely filled with letters.

## Design Decisions

- **Parallel arrays**: Separate `highlighted` and `highlight_colors` arrays allow flexible coloring
- **8-directional adjacency**: Supports Strands rule of diagonal moves and mid-word direction changes
- **Path-based highlighting**: Highlights entire paths at once rather than cell-by-cell
- **Bounds checking**: All operations validate coordinates to prevent out-of-bounds access

## Constraints

- Fixed 6x8 board size per Strands puzzle spec
- No word validation; relies on `word.py` for path-to-word conversion
