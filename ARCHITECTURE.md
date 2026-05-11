# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- `src/board.py`: 6x8 grid state, cell state tracking, adjacency checking, path validation
- `src/word.py`: Word finding algorithm (all directions, direction changes), path validation, theme word matching
- `src/game.py`: Game state management, turn flow, score tracking, hint system, win detection
- `src/ui.py`: Terminal rendering, user input parsing, display of board with highlights
- `src/data.py`: Themed word lists, spangram selection, board generation logic

## Interfaces

### board.py
- `Board(size=6x8)`: Initializes empty 6x8 grid
- `Board.place_letter(row, col, letter)`: Place letter at position
- `Board.get_cell(row, col)`: Get letter at position
- `Board.is_adjacent(pos1, pos2)`: Check if two cells are adjacent (8 directions)
- `Board.get_neighbors(row, col)`: Get all valid neighbor positions
- `Board.clear_highlight()`: Clear all highlights
- `Board.highlight_path(path, color)`: Highlight cells in path with color ('blue' or 'yellow')

### word.py
- `find_all_paths(board, word)`: Returns all valid paths through board that spell word
- `validate_path(board, path)`: Validate path follows adjacency rules and doesn't revisit cells
- `path_to_word(board, path)`: Convert path of coordinates to string word
- `get_possible_words(board, dictionary)`: Find all dictionary words that can be formed

### game.py
- `Game(theme_words: List[str], spangram: str, board: Board)`: Initialize game
- `Game.submit_path(path)`: Submit a path, returns (is_theme, is_spangram, message)`
- `Game.get_score()`: Get current score
- `Game.get_hints_available()`: Get number of hints unlocked (every 3 non-theme words)
- `Game.is_complete()`: Check if all theme words found and board filled
- `Game.get_remaining_words()`: Get list of unfound theme words
- `Game.get_found_words()`: Get list of found theme words

### ui.py
- `display_board(board, found_words, current_selection)`: Render board to terminal
- `parse_input(input_str)`: Parse user input into board coordinates
- `get_user_action()`: Get user command (move, select, submit, hint)
- `display_message(message)`: Display feedback message to user

### data.py
- `generate_board(theme_words, spangram)`: Generate 6x8 board containing all words
- `select_spangram(theme_words)`: Pick word that touches two opposite sides
- `get_theme_words(theme: str)`: Get themed word list for a category
- `generate_letter()`: Generate random letter for empty board positions

## Shared Data Structures

- `Position = Tuple[int, int]`: (row, col) coordinates, 0-indexed
- `Path = List[Position]`: Ordered list of positions forming a word path
- `Color = Literal['blue', 'yellow']`: Highlight colors
- `Cell = Dict[str, Any]`: {letter: str, highlighted: bool, color: str | None}
- `GameResult = Dict[str, Any]`: {is_theme: bool, is_spangram: bool, message: str, score: int}

## External Dependencies

- None (pure Python standard library implementation)
