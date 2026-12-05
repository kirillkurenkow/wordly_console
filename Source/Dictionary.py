import logging
import random
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pathlib import Path

__all__ = [
    'Dictionary',
]
Logger = logging.getLogger(__name__)


class Dictionary:
    """
    Class for working with words list
    """

    def __init__(self, filename: Path, shuffle: bool = True) -> None:
        self._shuffle = shuffle
        self._words = self._read_dictionary_file(filename)
        self._used_words = []

    def __getitem__(self, item) -> str:
        return (self._words + self._used_words)[item]

    @property
    def words_count(self) -> int:
        """
        Total words count in dictionary

        :return: Words count
        :rtype:  int
        """
        return len(self._words) + len(self._used_words)

    def shuffle_words(self) -> None:
        """
        Shuffle the words list

        :return: None
        """
        Logger.debug('Shuffling words ...')
        random.shuffle(self._words)

    def get_word(self) -> str:
        """
        Get a word from the dictionary

        :return: Word
        :rtype:  str
        """
        # If complete dictionary complete - reshuffle words
        if not self._words:
            Logger.info('All words complete!')
            self._words = self._used_words.copy()
            if self._shuffle:
                random.shuffle(self._words)
            self._used_words.clear()

        # Pick first word from dictionary
        word = self._words.pop()
        self._used_words.append(word)
        Logger.info('New word picked from the dictionary: "%s"', word)

        return word

    def _read_dictionary_file(self, filename: Path) -> list[str]:
        """
        Read the words list from a file

        :param Path filename: Dictionary file name

        :return: Words list
        :rtype:  list[str]
        """
        # Read dictionary file
        Logger.info('Reading dictionary file from "%s" ...', filename)
        with open(filename, encoding='utf-8', mode='r') as file:
            data = file.readlines()
        Logger.debug('Raw dictionary data: \n%s', data)

        data = [x.strip(' !.,;\n\t') for x in data]  # Remove extra characters
        data = [x.lower() for x in data if x]  # Set all words to lower case
        data = list(set(data))  # Remove same words
        Logger.info('Dictionary words: %s', '; '.join(data))

        # Check if dictionary is empty
        if not data:
            error = 'Dictionary file is empty'
            Logger.error(error)
            raise ValueError(error)

        # Shuffle words
        if self._shuffle:
            random.shuffle(data)

        return data
