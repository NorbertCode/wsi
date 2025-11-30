import math
import random
from dataclasses import dataclass
from two_player_games import State, Move, Player


@dataclass
class Result:
    move: Move
    score: float


class MiniMax:
    def start_minimax(self, state: State, max_player: Player, depth: int) -> Result:
        self._max_player = max_player
        return self._minimax(state, depth, -math.inf, math.inf)

    def _minimax(self, state: State, current_depth: int,
                 alpha: float, beta: float) -> Result:
        if state.is_finished() or current_depth <= 0:
            return Result(None, state.get_scores()[self._max_player])

        possible_moves = state.get_moves()
        random.shuffle(possible_moves)

        best_move: Move = None

        if state.get_current_player() == self._max_player:
            for move in possible_moves:
                next_state = state.make_move(move)

                result = self._minimax(next_state, current_depth - 1, alpha, beta)
                if result.score > alpha:
                    alpha = result.score
                    best_move = move

                if beta <= alpha:
                    break

            return Result(best_move, alpha)

        else:
            for move in possible_moves:
                next_state = state.make_move(move)

                result = self._minimax(next_state, current_depth - 1, alpha, beta)
                if result.score < beta:
                    beta = result.score
                    best_move = move

                if beta <= alpha:
                    break

            return Result(best_move, beta)
