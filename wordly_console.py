import os
import random

MINIMUM_DICTIONARY_LENGTH = 100
ATTEMPTS_PER_WORD = 7


class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    RESET = '\033[0m'


def read_dictionary(filename: str) -> list[str]:
    """
    Read a dictionary file

    :param str filename: Dictionary filename

    :return: List of words
    :rtype:  list[str]
    """
    # Check file path
    if not os.path.exists(filename):
        error = ''  # todo
        raise FileNotFoundError(error)
    elif not os.path.isfile(filename):
        error = ''  # todo
        raise FileNotFoundError(error)

    # Read file
    with open(filename, mode='r', encoding='utf-8') as file:
        data = file.readlines()
    data = [x.strip('!-., \n\t') for x in data]

    # Check data
    if not data:
        error = ''  # todo
        raise ValueError(error)
    elif len(data) < MINIMUM_DICTIONARY_LENGTH:
        error = ''  # todo
        raise ValueError(error)

    return data


def clear_console() -> None:
    """
    Clear console

    :return: None
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def print_guess(word: str, guess: str) -> None:
    for i in range(len(word)):
        if guess[i] == word[i]:
            print(f'{Colors.GREEN}{word[i]}{Colors.RESET}', end='')
        elif guess[i] in word:
            print(f'{Colors.YELLOW}{word[i]}{Colors.RESET}', end='')
        else:
            print(word[i], end='')


def main(dictionary_path: str) -> None:
    """
    Main cycle

    :param str dictionary_path: Word dictionary path

    :return: None
    """
    dictionary = read_dictionary(dictionary_path)
    clear_console()

    # Global cycle
    while True:
        word = random.choice(dictionary)
        attempts = 0
        guesses = []

        for _ in range(ATTEMPTS_PER_WORD):
            clear_console()
            ...


if __name__ == '__main__':
    main('')
