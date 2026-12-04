import os
from typing import TYPE_CHECKING

import colorama

colorama.init(autoreset=True)

if TYPE_CHECKING:
    from .Dictionary import Word


WORD_BASE_CHAR = '_'


class ConsolePrint:
    class Colors:
        BACK_GREEN = colorama.Back.LIGHTGREEN_EX
        FORE_GREEN = colorama.Fore.LIGHTGREEN_EX
        BACK_YELLOW = colorama.Back.LIGHTYELLOW_EX
        FORE_YELLOW = colorama.Fore.LIGHTYELLOW_EX
        BACK_RED = colorama.Back.LIGHTRED_EX
        FORE_RED = colorama.Fore.LIGHTRED_EX

        RESET = colorama.Style.RESET_ALL

    @staticmethod
    def ask_for_word() -> str:
        word = input('Input word: ')
        return word

    @staticmethod
    def word_base(word: Word) -> None:
        print(WORD_BASE_CHAR * len(word))

    @classmethod
    def guess(cls, word: Word, guess: str) -> None:
        for i in range(len(word)):
            if guess[i] == word[i]:
                print(cls.Colors.BACK_GREEN + guess[i], end=cls.Colors.RESET)
            elif guess[i] in word:
                # todo: Add multiple characters check
                print(cls.Colors.BACK_YELLOW + guess[i], end=cls.Colors.RESET)
            else:
                print(guess[i], end=cls.Colors.RESET)
        print()

    @classmethod
    def error(cls, error: str) -> None:
        print(cls.Colors.FORE_RED + error + '\n' * 2 + cls.Colors.RESET)

    @classmethod
    def win(cls, word: Word) -> None:
        print(cls.Colors.FORE_GREEN + 'Win!' + cls.Colors.RESET)
        print(f'Attempts: {len(word.guesses)}')

    @classmethod
    def lose(cls, word: Word) -> None:
        print(cls.Colors.FORE_RED + 'Lose!' + cls.Colors.RESET)
        print(f'Answer: {word}')

    @staticmethod
    def clear() -> None:
        os.system('cls' if os.name == 'nt' else 'clear')
