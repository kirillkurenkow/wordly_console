import logging
import os
import sys
from typing import Callable

import colorama

from .Statistics import Statistics, GameStats, GameResult
from .Dictionary import Dictionary

__all__ = [
    'Wordly',
]

Logger = logging.getLogger(__name__)

# Colorama init
colorama.init(autoreset=True)
Fore = colorama.Fore
Back = colorama.Back
RESET = colorama.Style.RESET_ALL


class Wordly:
    def __init__(self, dictionary: Dictionary, statistics: Statistics, dict_only: bool = False) -> None:
        self._Dictionary = dictionary
        self._Statistics = statistics
        self._dict_only = dict_only

    @staticmethod
    def clear_console() -> None:
        """
        Clear the console

        :return: None
        """
        Logger.debug('Clearing console ...')
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_game_menu(
        self,
        menu: dict[str, Callable],
        back_option_name: str | None = None,
        back_option_func: Callable | None = None,
    ) -> Callable:
        """
        Print the game menu

        :param dict[str, Callable] menu:             Menu dict (menu_option: menu_function)
        :param str | None          back_option_name: Back/exit menu option name
        :param Callable | None     back_option_func: Back/exit menu option function

        :return: Chosen menu function
        :rtype:  Callable
        """
        # Print game menu
        self.clear_console()
        print('GAME MENU')
        for i, (name, function) in enumerate(menu.items()):
            print(f'{i + 1}. {name}')
        if back_option_name and back_option_func:
            print(f'0. {back_option_name}')
        print()

        # Get menu choice
        while True:
            choice = input('\n>> ')
            try:
                choice = int(choice)
            except ValueError:
                pass
            if choice not in range(1 - int(bool(back_option_name and back_option_func)), len(menu) + 1):
                Logger.warning('Invalid menu choice: "%s"', choice)
                return self.print_game_menu(
                    menu=menu,
                    back_option_name=back_option_name,
                    back_option_func=back_option_func,
                )
            break
        Logger.info('User menu choice: "%s"', list(menu.keys())[choice - 1])

        # Return chosen function
        if choice == 0:
            return back_option_func
        else:
            return list(menu.values())[choice - 1]

    @staticmethod
    def _print_guess(word: str, guess: str) -> None:
        """
        Print user guess with colors

        :param str word:  Chosen word
        :param str guess: User guess

        :return: None
        """
        # 0 - Wrong
        # 1 - Right char
        # 2 - Right place
        colors_mapping = {
            0: Back.LIGHTWHITE_EX + Fore.LIGHTBLACK_EX,
            1: Back.LIGHTYELLOW_EX + Fore.LIGHTWHITE_EX,
            2: Back.LIGHTGREEN_EX + Fore.LIGHTWHITE_EX,
        }
        result = {x: 0 for x in guess}
        right_chars = {}
        for i, char in enumerate(guess):
            if word[i] == char:
                result[char] = 2
            elif char in word:
                right_chars.setdefault(char, 0)
                right_chars[char] += 1
        for i, char in enumerate(guess):
            if char in right_chars:
                if right_chars[char] > 0:
                    result[char] = 1
                    right_chars[char] -= 1
        for char, index in result.items():
            print(colors_mapping[index] + char.upper() + RESET, end='')
        print()

    @staticmethod
    def _print_keyboard(word: str, guesses: list[str], right_place: list[str] | None = None) -> None:
        """
        Print keyboard with colors

        :param str              word:        Chosen word
        :param str              guesses:     User guess
        :param list[str] | None right_place: Characters that are in the word and in the right place

        :return: None
        """
        chars_in_place = set(right_place) if right_place else set()
        chars_in_word = set()
        used_chars = set()

        for guess in guesses:
            for char in guess:
                if char in word:
                    chars_in_word.add(char)
                used_chars.add(char)

        rows = [
            'йцукенгшщзхъ',
            'фывапролджэ',
            'ячсмитьбю',
        ]
        print()
        for row in rows:
            print('  ' * ((len(max(rows, key=len)) - len(row)) // 2), end='')
            for char in row:
                if char in chars_in_place:
                    print(
                        Back.LIGHTGREEN_EX + Fore.LIGHTWHITE_EX + char.upper() + RESET,
                        end=Back.LIGHTBLACK_EX + ' ' + RESET,
                    )
                elif char in chars_in_word:
                    print(
                        Back.LIGHTYELLOW_EX + Fore.LIGHTWHITE_EX + char.upper() + RESET,
                        end=Back.LIGHTBLACK_EX + ' ' + RESET,
                    )
                elif char in used_chars:
                    print(
                        Back.LIGHTWHITE_EX + Fore.LIGHTBLACK_EX + char.upper() + RESET,
                        end=Back.LIGHTBLACK_EX + ' ' + RESET,
                    )
                else:
                    print(
                        Back.LIGHTBLACK_EX + Fore.LIGHTWHITE_EX + char.upper() + RESET,
                        end=Back.LIGHTBLACK_EX + ' ' + RESET,
                    )
            print()
        print()

    def play(self) -> None:
        """
        Play cycle

        :return: None
        """
        # Words cycle
        while True:
            error = ''
            won = False
            word = self._Dictionary.get_word()
            chosen_word_hint = ['_'] * len(word)
            guesses = []

            # Word cycle
            while True:
                self.clear_console()

                if error:
                    print(error + '\n')

                # Print attempts left
                print(f'Attempts left: {Fore.LIGHTBLUE_EX}{len(word) + 2 - len(guesses)}{RESET}')

                # Print chosen word hint
                chosen_word_hint_text = [(Back.LIGHTWHITE_EX + Fore.LIGHTBLACK_EX + '_' + RESET) if x == '_' else (
                            Back.LIGHTGREEN_EX + Fore.LIGHTWHITE_EX + x.upper() + RESET) for x in
                                         chosen_word_hint]  # noqa  # type: ignore
                print(f'Chosen word: ', end='')
                for char in chosen_word_hint_text:
                    print(char, end='')
                print()

                # Print guesses history
                for guess in guesses:
                    self._print_guess(word, guess)

                # Print keyboard
                self._print_keyboard(word, guesses)

                # Ask for a guess
                guess = input('>> ').strip().lower()
                Logger.info('User guess: "%s"', guess)
                if len(guess) != len(word):
                    error = Fore.LIGHTRED_EX + f'Guess must be {len(word)} characters long' + RESET
                    continue
                if self._dict_only and (guess not in self._Dictionary):
                    error = Fore.LIGHTRED_EX + f'Word "{guess}" is not in the dictionary' + RESET
                    continue
                guesses.append(guess)

                # Check guess
                for i, char in enumerate(guess):
                    if word[i] == char:
                        chosen_word_hint[i] = char

                if guess == word:
                    won = True
                    break

                if len(guesses) > len(word) + 2:
                    Logger.info('Maximum attempts reached')
                    break

            if won:
                game_result = GameResult.WIN
                Logger.info('User win!')
                print(Fore.LIGHTGREEN_EX + 'YOU WON!' + RESET)
            else:
                game_result = GameResult.LOSS
                Logger.info('User lose!')
                print(Fore.LIGHTRED_EX + 'YOU LOSE!' + RESET)
                print(f'The answer is: ' + Fore.LIGHTBLUE_EX + word.upper() + RESET)


            game_stats = GameStats(
                word=word,
                guesses=guesses,
                result=game_result,
            )
            self._Statistics.add_game_result(game_stats)

            input_ = input('\nPress any key to continue or press 0 to go back to the main menu ...\n>> ').strip()
            if input_ == '0':
                return

    def settings(self) -> None:
        # todo: Settings menu
        pass

    def statistics(self) -> None:
        base_color = Fore.LIGHTBLUE_EX
        if self._Statistics.win_percentage:
            if self._Statistics.win_percentage >= 50:
                win_percentage_color = Fore.LIGHTGREEN_EX
            else:
                win_percentage_color = Fore.LIGHTRED_EX
        else:
            win_percentage_color = Fore.LIGHTYELLOW_EX
        average_attempts_color = base_color if self._Statistics.average_attempts else Fore.LIGHTYELLOW_EX
        games_won_color = Fore.LIGHTGREEN_EX if self._Statistics.win_count else Fore.LIGHTYELLOW_EX
        games_lost_color = Fore.LIGHTRED_EX if self._Statistics.lose_count else Fore.LIGHTYELLOW_EX
        current_win_streak_color = Fore.LIGHTGREEN_EX if self._Statistics.win_streak else Fore.LIGHTYELLOW_EX
        max_win_streak_color = Fore.LIGHTGREEN_EX if self._Statistics.max_win_streak else Fore.LIGHTYELLOW_EX

        statistics_message = \
            'User statistics\n' \
            f'Games played: {base_color}{self._Statistics.games_played}{RESET}\n' \
            f'Games won: {games_won_color}{self._Statistics.win_count}{RESET}\n' \
            f'Games lost: {games_lost_color}{self._Statistics.lose_count}{RESET}\n' \
            f'Win percentage: {win_percentage_color}{self._Statistics.win_percentage}{RESET}\n' \
            f'Average attempts: {average_attempts_color}{self._Statistics.average_attempts}{RESET}\n' \
            f'Current win streak: {current_win_streak_color}{self._Statistics.win_streak}{RESET}\n' \
            f'Maximum win streak: {max_win_streak_color}{self._Statistics.max_win_streak}{RESET}\n'

        self.clear_console()
        print(statistics_message)
        input('\nPress any key to go back to the main menu ...')

    def help(self) -> None:
        """
        Print the help message

        :return: None
        """
        self.clear_console()

        help_message = 'How to play:\n' \
                       '* Type any word (length must be the same as the chosen word)\n' \
                       f'* {Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}GREEN background{RESET} ' \
                       f'letters are in the chosen word and in the right position\n' \
                       f'* {Back.LIGHTYELLOW_EX}{Fore.LIGHTWHITE_EX}YELLOW background{RESET} ' \
                       f'letters are in the chosen word but in the wrong position\n' \
                       f'* {Back.LIGHTWHITE_EX}{Fore.LIGHTBLACK_EX}WHITE background{RESET} ' \
                       f'letters are not in the chosen word and you already tried them\n' \
                       f'* {Back.LIGHTBLACK_EX}{Fore.LIGHTWHITE_EX}WHITE foreground{RESET} ' \
                       f'letters are not in the chosen word and you have not tried them\n' \
                       '\n\nFor example:\n' \
                       f'The chosen word is "{Back.LIGHTBLUE_EX}{Fore.LIGHTWHITE_EX}HOUSE{RESET}"\n' \
                       '-> You try ' \
                       f'{Back.LIGHTYELLOW_EX}{Fore.LIGHTWHITE_EX}S{RESET}' \
                       f'{Back.LIGHTWHITE_EX}{Fore.LIGHTBLACK_EX}C{RESET}' \
                       f'{Back.LIGHTYELLOW_EX}{Fore.LIGHTWHITE_EX}O{RESET}' \
                       f'{Back.LIGHTWHITE_EX}{Fore.LIGHTBLACK_EX}R{RESET}' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}E{RESET}' \
                       '\n' \
                       '---> ' \
                       f'{Back.LIGHTYELLOW_EX}{Fore.LIGHTWHITE_EX}S{RESET}' \
                       ' and ' \
                       f'{Back.LIGHTYELLOW_EX}{Fore.LIGHTWHITE_EX}O{RESET}' \
                       ' are in the chosen word but in the wrong position\n' \
                       '---> ' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}E{RESET}' \
                       ' is in the word and in the right position\n' \
                       '---> ' \
                       f'{Back.LIGHTWHITE_EX}{Fore.LIGHTBLACK_EX}C{RESET}' \
                       ' and ' \
                       f'{Back.LIGHTWHITE_EX}{Fore.LIGHTBLACK_EX}R{RESET}' \
                       ' are not in the word\n' \
                       '-> You try ' \
                       f'{Back.LIGHTWHITE_EX}{Fore.LIGHTBLACK_EX}M{RESET}' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}O{RESET}' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}U{RESET}' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}S{RESET}' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}E{RESET}' \
                       '\n' \
                       '---> ' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}O{RESET}, ' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}U{RESET}, ' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}S{RESET} and ' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}E{RESET}' \
                       ' are in the word and in the right position\n' \
                       '---> ' \
                       f'{Back.LIGHTWHITE_EX}{Fore.LIGHTBLACK_EX}M{RESET}' \
                       ' is not in the word\n' \
                       'You try ' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}H{RESET}' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}O{RESET}' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}U{RESET}' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}S{RESET}' \
                       f'{Back.LIGHTGREEN_EX}{Fore.LIGHTWHITE_EX}E{RESET}' \
                       '\n' \
                       f'-> {Fore.LIGHTGREEN_EX}You won!{RESET}'

        print(help_message)
        print()
        Logger.debug('Printed help message')

        input('Press any key to go back to the main menu ...')

    @staticmethod
    def exit() -> None:
        """
        Exit the game

        :return: None
        """
        Logger.info('Exiting ...')
        sys.exit(0)

    def main_cycle(self) -> None:
        """
        Main game cycle

        :return: None
        """
        game_menu = {
            'Play': self.play,
            'Settings (not implemented)': self.settings,
            'Statistics (not implemented)': self.statistics,
            'Help': self.help,
        }
        try:
            while True:
                menu_choice = self.print_game_menu(
                    menu=game_menu,
                    back_option_name='Exit',
                    back_option_func=self.exit,
                )
                menu_choice()
        except KeyboardInterrupt:
            Logger.info('Keyboard interrupt!')
            self.exit()
