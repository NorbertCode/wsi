import math
from two_player_games.games.dots_and_boxes import DotsAndBoxesState, Player


class MiniMax:
    def __init__(self, depth: int):
        self._depth = depth
        self._max_player = None

    def start_minimax(self, state: DotsAndBoxesState, max_player: Player,
                      current_depth: int) -> int:
        self._max_player = max_player
        return self._minimax(state, current_depth, -math.inf, math.inf)

    def _minimax(self, state: DotsAndBoxesState, current_depth: int,
                alpha: float, beta: float) -> int:
        if state.is_finished() or current_depth <= 0:
            return state.get_scores()[self._max_player]

        if state.get_current_player() == self._max_player:
            for move in state.get_moves():
                next_state = state.make_move(move)

                alpha = max(alpha, self._minimax(next_state, current_depth - 1, alpha, beta))

                if beta <= alpha:
                    return beta

            return alpha

        else:
            for move in state.get_moves():
                next_state = state.make_move(move)

                beta = min(beta, self._minimax(next_state, current_depth - 1, alpha, beta))

                if beta <= alpha:
                    return beta

            return beta
