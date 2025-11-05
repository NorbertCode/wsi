from pathlib import Path
from matplotlib import pyplot as plt
from minimax import MiniMax
from two_player_games.games.dots_and_boxes import DotsAndBoxes, Player


SIZE = 4
TRIES = 10
START_DEPTH = 1
END_DEPTH = 5

SAVE_PATH = Path("results") / f"S{SIZE}"


def do_best_move(m: MiniMax, game: DotsAndBoxes, player: Player, depth: int):
    while game.get_current_player() == player:
        best_move = m.start_minimax(game.state, player, depth).move
        if best_move is None:
            break
        game.make_move(best_move)

    print(str(game))


def play_game(player1: Player, player2: Player, p1_depth: int, p2_depth: int) -> Player:
    game = DotsAndBoxes(SIZE, player1, player2)
    m = MiniMax()

    while not game.is_finished():
        do_best_move(m, game, player1, p1_depth)

        if game.is_finished():
            break

        do_best_move(m, game, player2, p2_depth)

    return game.get_winner()


if __name__ == "__main__":
    SAVE_PATH.mkdir(parents=True, exist_ok=True)

    player1 = Player("1")
    player2 = Player("2")

    for p1_depth in range(START_DEPTH, END_DEPTH + 1):
        for p2_depth in range(START_DEPTH, END_DEPTH + 1):
            p1_wins = 0
            p2_wins = 0

            for _ in range(TRIES):
                winner = play_game(player1, player2, p1_depth, p2_depth)
                if winner == player1:
                    p1_wins += 1
                else:
                    p2_wins += 1

            plt.title(f"{TRIES} tries, P1 Depth: {p1_depth}, P2 Depth: {p2_depth}")
            plt.pie([p1_wins, p2_wins], labels=["Player 1 Wins", "Player 2 Wins"])

            plt.savefig(SAVE_PATH / f"S{SIZE}.T{TRIES}.D1{p1_depth}.D2{p2_depth}.png")
            plt.clf()
