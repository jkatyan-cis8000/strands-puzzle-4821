from board import Board
from data import generate_board, select_spangram, get_theme_words, THEME_WORDS
from game import Game
from ui import display_board, parse_input, display_message, display_score, display_found_words, display_remaining_words

THEME = "SPHERE"


def main():
    print("Welcome to NYT Strands Puzzle!")
    print(f"Theme: {THEME}\n")

    theme_words = get_theme_words(THEME)
    spangram = select_spangram(theme_words)

    board = generate_board(theme_words, spangram)
    game = Game(theme_words, spangram, board)

    while not game.is_complete():
        display_board(board, game.get_found_words())
        display_score(game.get_score(), game.get_hints_available())
        display_remaining_words(game.get_remaining_words())

        action = input("\nEnter coordinates or command: ").strip().lower()

        if action == 'quit':
            print("Thanks for playing!")
            break
        elif action == 'hint':
            hints = game.get_hints_available()
            if hints > 0:
                remaining = game.get_remaining_words()
                if remaining:
                    print(f"\nHint: Try finding '{remaining[0]}'")
                    game.non_theme_words_found -= 1
            else:
                print("\nNo hints available yet. Find 3 non-theme words to unlock a hint.")
        elif action == 'clear':
            board.clear_highlight()
        else:
            path = parse_input(action)
            if path:
                result = game.submit_path(path)
                display_message(result['message'])
            else:
                display_message("Invalid input. Enter coordinates like '0,0 0,1 0,2'")

    if game.is_complete():
        print("\n" + "=" * 40)
        print("      PUZZLE COMPLETE!")
        print("=" * 40)
        print(f"\nFinal Score: {game.get_score()}")
        print(f"Found {len(game.get_found_words())} words")
        display_found_words(game.get_found_words(), theme_words)


if __name__ == "__main__":
    main()
