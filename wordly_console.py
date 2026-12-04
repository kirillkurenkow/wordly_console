import sys

from Source import (
    Dictionary,
    Wordly,
    ConsolePrint,
)

VERSION = '0.0.3'
DICTIONARY_FILENAME = 'words.txt'


def main():
    dictionary = Dictionary(DICTIONARY_FILENAME)
    game = Wordly(dictionary)

    while True:
        ConsolePrint.clear()
        game.play_word()
        input('\n\nЧтобы продолжить нажмите любую клавишу ...')


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(-1)
