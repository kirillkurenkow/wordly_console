import json
import logging
from enum import StrEnum
from pathlib import Path
from typing import (
    Any,
    Iterator,
)

__all__ = [
    'GameResult',
    'GameStats',
    'Statistics',
]
Logger = logging.getLogger(__name__)


class GameResult(StrEnum):
    WIN = 'win'
    LOSS = 'loss'


class GameStats:
    def __init__(self, word: str, guesses: list[str], result: GameResult) -> None:
        self._word = word
        self._guesses = guesses.copy()
        self._result = result

    @property
    def word_length(self) -> int:
        return len(self._word)

    @property
    def guesses_count(self) -> int:
        return len(self._guesses)

    @property
    def result(self) -> GameResult:
        return self._result

    def to_dict(self) -> dict[str, Any]:
        """
        Convert game result to dictionary

        :return: Game result dictionary
        :rtype:  dict[str, Any]
        """
        data = {
            'word': self._word,
            'guesses': self._guesses,
            'result': self._result.value,
        }

        return data

    def __iter__(self) -> Iterator[tuple[str, Any]]:
        return iter(self.to_dict().items())

    def __str__(self) -> str:
        return str(dict(self))


class Statistics:
    def __init__(self, filename: Path):
        self._filename = filename
        self._games: list[GameStats] = []
        self._read_stats()

    @property
    def games_played(self) -> int:
        return len(self._games)

    @property
    def win_count(self) -> int:
        games = [x for x in self._games if x.result == GameResult.WIN]

        return len(games)

    @property
    def lose_count(self) -> int:
        games = [x for x in self._games if x.result == GameResult.LOSS]

        return len(games)

    @property
    def win_percentage(self) -> float | None:
        if self.win_count > 0:
            result = round((self.win_count / self.games_played) * 100, 2)
            return result

        return None

    @property
    def average_attempts(self) -> float | None:
        attempts = [x.guesses_count for x in self._games]
        average_attempts = None
        if attempts:
            average_attempts = round(sum(attempts) / len(self._games), 2)

        return average_attempts

    @property
    def win_streak(self) -> int:
        streak = 0
        for game in self._games[::-1]:
            if game.result == GameResult.LOSS:
                break
            streak += 1

        return streak

    @property
    def max_win_streak(self) -> int:
        max_streak = 0
        streak = 0
        for game in self._games:
            if game.result == GameResult.WIN:
                streak += 1
            else:
                if streak > max_streak:
                    max_streak = streak
                    streak = 0
        if streak > max_streak:
            max_streak = streak

        return max_streak

    def add_game_result(self, game: GameStats) -> None:
        """
        Add game result to statistics

        :param GameStats game: GameStats object

        :return: None
        """
        self._games.append(game)
        Logger.info(f'New game added to statistics: {game}')

    def _read_stats(self) -> None:
        """
        Read statistics from file if it exists

        :return: None
        """
        if self._filename.exists():
            Logger.info('Reading statistics from "%s" ...', self._filename)
            with self._filename.open(mode='r', encoding='utf-8') as file:
                data = json.load(file)
            games = [GameStats(
                word=game_result['word'],
                guesses=game_result['guesses'],
                result=GameResult(game_result['result']),
            ) for game_result in data]
            self._games = games
            Logger.info('Statistics successfully read')
        else:
            Logger.info('No statistics file found at "%s" ...', self._filename)

    def _write_stats(self) -> None:
        """
        Write statistics to file

        :return: None
        """
        games = [dict(x) for x in self._games]
        Logger.info('Writing statistics to "%s" ...', self._filename)
        with self._filename.open(mode='w', encoding='utf-8') as file:
            json.dump(games, file, indent=4, ensure_ascii=False)
        Logger.info('Statistics successfully written', self._filename)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._write_stats()
