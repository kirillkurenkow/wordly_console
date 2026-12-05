from argparse import (
    ArgumentParser,
    ArgumentTypeError,
)
from pathlib import Path

from Source import (
    Dictionary,
    Wordly,
    Statistics,
)

VERSION = '0.0.4'
BASE_DICTIONARY_FILENAME = Path(__file__).parent / 'words.txt'
STATISTICS_FILENAME = Path(__file__).parent / '.statistics.txt'


def check_path(value: str) -> Path:
    """
    Check if a path is valid

    :param str value: Path to check

    :return: Given path
    :rtype:  str
    """
    path = Path(value)
    if path.exists():
        if path.is_file():
            return path
    raise ArgumentTypeError(f"{value} is not a valid path")


def main(dictionary_filename: Path) -> None:
    dictionary = Dictionary(dictionary_filename)
    statistics = Statistics(STATISTICS_FILENAME)
    with statistics:
        game = Wordly(dictionary, statistics)
    game.main_cycle()


if __name__ == '__main__':
    ArgParser = ArgumentParser(description='Wordly Console')
    ArgParser.add_argument('--version', action='version', version=VERSION)
    ArgParser.add_argument(
        '-f, --dictionary-file-path',
        action='store',
        dest='filename',
        type=check_path,
        required=False,
        default=BASE_DICTIONARY_FILENAME,
        help='Dictionary file path',
    )
    ScriptArgs = ArgParser.parse_args()
    DICTIONARY_FILENAME = ScriptArgs.filename
    main(DICTIONARY_FILENAME)
