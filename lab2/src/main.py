from minimax import MiniMax
from two_player_games.games.dots_and_boxes import DotsAndBoxes, Player


SIZE = 2
PLAYER_1_DEPTH = 5
PLAYER_2_DEPTH = 2


def do_best_move(game: DotsAndBoxes, player: Player, depth: int):
    while game.get_current_player() == player:
        best_move = m.start_minimax(game.state, player, depth).move
        if best_move is None:
            break
        game.make_move(best_move)

    print(str(game))


if __name__ == "__main__":
    player1 = Player("1")
    player2 = Player("2")

    game = DotsAndBoxes(SIZE, player1, player2)
    m = MiniMax()

    while not game.is_finished():
        do_best_move(game, player1, PLAYER_1_DEPTH)

        if game.is_finished():
            break

        do_best_move(game, player2, PLAYER_2_DEPTH)
