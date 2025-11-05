import math
from dataclasses import dataclass
from two_player_games import State, Move, Player


@dataclass
class Result:
    move: Move
    score: float


class MiniMax:
    def __init__(self, depth: int):
        self._depth = depth
        self._max_player: Player = None

    def start_minimax(self, state: State, max_player: Player,
                      current_depth: int) -> Result:
        self._max_player = max_player
        return self._minimax(state, None, current_depth, -math.inf, math.inf)

    def _minimax(self, state: State, prev_move: Move,
                 current_depth: int, alpha: float, beta: float) -> Result:
        if state.is_finished() or current_depth <= 0:
            return Result(prev_move, state.get_scores()[self._max_player])

        best_move: Move = None

        if state.get_current_player() == self._max_player:
            for move in state.get_moves():
                next_state = state.make_move(move)

                result = self._minimax(next_state, move, current_depth - 1, alpha, beta)
                if result.score > alpha:
                    alpha = result.score
                    best_move = result.move

                if beta <= alpha:
                    break

            return Result(best_move, alpha)

        else:
            for move in state.get_moves():
                next_state = state.make_move(move)

                result = self._minimax(next_state, move, current_depth - 1, alpha, beta)
                if result.score < beta:
                    beta = result.score
                    best_move = result.move

                if beta <= alpha:
                    break

            return Result(best_move, beta)
