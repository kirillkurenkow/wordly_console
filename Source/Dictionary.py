import random


class Word(str):
    def __init__(self, value: str) -> None:
        super().__init__()
        self._value = value
        self._guesses = []
        self._chars_in_place = []
        self._chars_exist = []
        self._solved = False

    def reinitialize(self) -> None:
        self._solved = False
        self._guesses.clear()
        self._chars_in_place.clear()
        self._chars_exist.clear()

    def make_guess(self, guess: str) -> None:
        self._guesses.append(guess)
        if guess == self:
            self._solved = True
        for i, char in enumerate(guess):
            if self[i] == char:
                self._chars_in_place.append(char)
            elif char in self:
                # todo Add multiple characters check
                self._chars_exist.append(char)

    @property
    def used(self) -> bool:
        return bool(self._guesses)

    @property
    def guesses_count(self) -> int:
        return len(self._guesses)

    @property
    def guesses(self) -> list[str]:
        return self._guesses.copy()

    @property
    def chars_in_place(self) -> list[str]:
        return self._chars_in_place.copy()

    @property
    def chars_exist(self) -> list[str]:
        return self._chars_exist.copy()

    @property
    def solved(self) -> bool:
        return self._solved


class Dictionary:
    def __init__(self, filename: str, shuffle: bool = True) -> None:
        self._words = self._read_dictionary_file(filename, shuffle=shuffle)

    @property
    def words_solved(self) -> int:
        words_solved = [word for word in self._words if word.solved]

        return len(words_solved)

    @property
    def words_total(self) -> int:
        return len(self._words)

    def reinitialize_words(self) -> None:
        random.shuffle(self._words)
        for word in self._words:
            word.reinitialize()

    def get_word(self) -> Word:
        for word in self._words:
            if not word.used:
                return word

        # todo: Warning: all words used
        self.reinitialize_words()
        return self.get_word()


    @staticmethod
    def _read_dictionary_file(filename: str, shuffle: bool = True) -> list[Word]:
        with open(filename, encoding='utf-8', mode='r') as file:
            data = file.readlines()

        data = [x.strip(' !.,;\n\t') for x in data]
        data = [x.lower() for x in data]
        words = [Word(x) for x in data]

        if shuffle:
            random.shuffle(words)

        return words
