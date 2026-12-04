from .Dictionary import Dictionary, Word
from .ConsolePrint import ConsolePrint


class Wordly:
    def __init__(self, dictionary: Dictionary) -> None:
        self._Dictionary = dictionary

    def play_word(self) -> None:
        word = self._Dictionary.get_word()
        max_attempts = len(word) + 3
        error = ''

        while True:
            ConsolePrint.clear()

            # Print errors
            if error:
                ConsolePrint.error(error)
                error = ''

            # Print current state
            ConsolePrint.word_base(word)
            for guess in word.guesses:
                ConsolePrint.guess(word, guess)

            # Print keyboard
            ConsolePrint.keyboard(word)

            # Make guess
            guess = ConsolePrint.ask_for_word()
            if not len(guess) == len(word):
                error = f'Wrong word length! The word is {len(word)} characters long!'
                continue
            word.make_guess(guess)

            if word.solved:
                ConsolePrint.win(word)
                break

            if word.guesses_count >= max_attempts:
                ConsolePrint.lose(word)
                break
