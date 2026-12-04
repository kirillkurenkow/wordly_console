import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .Dictionary import Word


WORD_BASE_CHAR = '_'


class ConsolePrint:
    @staticmethod
    def ask_for_word() -> str:
        word = input('Input word: ')
        return word

    @staticmethod
    def word_base(word: Word) -> None:
        print(WORD_BASE_CHAR * len(word))

    @staticmethod
    def guess(word: Word, guess: str) -> None:
        for i in range(len(word)):
            if guess[i] == word[i]:
                print(guess[i] + '!', end=' ')
            elif guess[i] in word:
                # todo: Сделать проверку на несколько букв
                print(guess[i] + '.', end=' ')
            else:
                print(guess[i] + '-', end=' ')
        print()

    @staticmethod
    def error(error: str) -> None:
        print(error + '\n' * 2)

    @staticmethod
    def win(word: Word) -> None:
        print('Win!')
        print(f'Attempts: {len(word.guesses)}')

    @staticmethod
    def lose(word: Word) -> None:
        print('Lose!')
        print(f'Answer: {word}')

    @staticmethod
    def clear() -> None:
        os.system('cls' if os.name == 'nt' else 'clear')
