from typing import List, Tuple, Optional, Dict, Any
from board import Board

Position = Tuple[int, int]
Path = List[Position]


def display_board(board: Board, found_words: List[str], current_selection: Optional[Path] = None) -> None:
    print("\n" + "=" * 40)
    print("        NYT STRANDS PUZZLE")
    print("=" * 40 + "\n")

    for row in range(board.size[0]):
        for col in range(board.size[1]):
            cell_letter = board.get_cell(row, col)
            is_highlighted = board.highlighted[row][col]
            highlight_color = board.highlight_colors[row][col]

            if is_highlighted:
                if highlight_color == 'yellow':
                    print(f"\033[1;33m{cell_letter}\033[0m ", end='')
                elif highlight_color == 'blue':
                    print(f"\033[1;34m{cell_letter}\033[0m ", end='')
                else:
                    print(f"\033[1m{cell_letter}\033[0m ", end='')
            elif current_selection and (row, col) in current_selection:
                print(f"\033[1;36m{cell_letter}\033[0m ", end='')
            else:
                print(f"{cell_letter} ", end='')
        print()
    print()


def parse_input(input_str: str) -> Optional[Path]:
    try:
        parts = input_str.strip().split()
        if len(parts) < 2:
            return None

        path = []
        for part in parts:
            if ',' in part:
                row, col = part.split(',')
                row = int(row.strip())
                col = int(col.strip())
                path.append((row, col))
            elif len(part) == 2:
                row = int(part[0])
                col = int(part[1])
                path.append((row, col))

        if path:
            return path
        return None
    except (ValueError, IndexError):
        return None


def get_user_action() -> str:
    print("\nCommands:")
    print("  Enter coordinates (e.g., '0,0 0,1 0,2 0,3')")
    print("  'hint' - get a hint")
    print("  'clear' - clear current selection")
    print("  'quit' - exit game")
    return input("\n> ").strip().lower()


def display_message(message: str) -> None:
    print(f"\n{message}")


def display_found_words(found_words: List[str], theme_words: List[str]) -> None:
    print("\nFound words:")
    theme_set = set(theme_words)
    found_spangram = False

    for word in found_words:
        if word in theme_set:
            print(f"  \033[1;34m{word}\033[0m (theme)")
        elif not found_spangram:
            print(f"  \033[1;33m{word}\033[0m (spangram)")
            found_spangram = True
        else:
            print(f"  {word}")


def display_score(score: int, hints_available: int) -> None:
    print(f"\nScore: {score} | Hints: {hints_available}")


def display_remaining_words(remaining: List[str]) -> None:
    if remaining:
        print(f"\nRemaining theme words: {', '.join(remaining)}")
