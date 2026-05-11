from typing import List, Tuple, Dict, Optional
from board import Board
from word import find_all_paths, validate_path, path_to_word

Position = Tuple[int, int]
Path = List[Position]


class Game:
    def __init__(self, theme_words: List[str], spangram: str, board: Board):
        self.theme_words = theme_words
        self.spangram = spangram
        self.board = board
        self.found_words: List[str] = []
        self.found_spangram = False
        self.score = 0
        self.found_theme_count = 0
        self.non_theme_words_found = 0
    
    def submit_path(self, path: Path) -> Dict[str, any]:
        if not validate_path(self.board, path):
            return {
                "is_theme": False,
                "is_spangram": False,
                "message": "Invalid path",
                "score": 0
            }
        
        word = path_to_word(self.board, path)
        
        if word in self.found_words:
            return {
                "is_theme": False,
                "is_spangram": False,
                "message": "Word already found",
                "score": 0
            }
        
        is_spangram = word == self.spangram
        is_theme = word in self.theme_words
        
        if is_spangram:
            self.found_spangram = True
            self.found_words.append(word)
            self.score += 100
            self.board.highlight_path(path, "yellow")
            return {
                "is_theme": True,
                "is_spangram": True,
                "message": "Spangram found!",
                "score": 100
            }
        
        if is_theme:
            self.found_words.append(word)
            self.found_theme_count += 1
            self.score += len(word)
            self.board.highlight_path(path, "blue")
            return {
                "is_theme": True,
                "is_spangram": False,
                "message": f"Theme word found: {word}",
                "score": len(word)
            }
        
        self.found_words.append(word)
        self.non_theme_words_found += 1
        self.score += len(word)
        return {
            "is_theme": False,
            "is_spangram": False,
            "message": f"Word found: {word}",
            "score": len(word)
        }
    
    def get_score(self) -> int:
        return self.score
    
    def get_hints_available(self) -> int:
        return self.non_theme_words_found // 3
    
    def is_complete(self) -> bool:
        if self.found_theme_count != len(self.theme_words):
            return False
        return self.found_spangram
    
    def get_remaining_words(self) -> List[str]:
        return [w for w in self.theme_words if w not in self.found_words]
    
    def get_found_words(self) -> List[str]:
        return self.found_words.copy()
