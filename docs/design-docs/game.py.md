# design-docs/game.py

## Overview
The `game.py` module manages game state, scoring, hints, and win detection for the Strands puzzle.

## Components

### `Game` class
Tracks the complete state of a puzzle session.

#### Constructor: `__init__(theme_words, spangram, board)`
Initializes game with:
- `theme_words`: List of target words to find
- `spangram`: Special word touching two opposite sides
- `board`: Board instance for word lookup

#### `submit_path(path) -> Dict`
Submits a path and returns result with:
- `is_theme`: Whether word is a theme word
- `is_spangram`: Whether word is the spangram
- `message`: User feedback
- `score`: Points earned

Scoring rules:
- Spangram: +100 points, yellow highlight
- Theme word: +length points, blue highlight
- Non-theme word: +length points

#### `get_score() -> int`
Returns total score.

#### `get_hints_available() -> int`
Returns number of hints unlocked (every 3 non-theme words).

#### `is_complete() -> bool`
Returns True when all theme words found AND spangram found.

#### `get_remaining_words() -> List[str]`
Returns list of unfound theme words.

#### `get_found_words() -> List[str]`
Returns list of all found words.

## Design Decisions

- **No duplicate tracking**: Words cannot be found twice
- **Separate spangram tracking**: Spangram must be found separately from theme words for win condition
- **Non-theme counting**: Used for hint system (every 3 unlocks hint)
- **Stateful highlights**: Board is modified to show found words

## Win Condition

Puzzle complete when:
1. All theme words have been found
2. The spangram has been found

## Constraints

- Uses `validate_path`, `path_to_word` from `word.py`
- Requires `Board` class with `highlight_path`, `get_cell`, `is_adjacent` methods
