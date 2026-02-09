from pathlib import Path
from matplotlib import pyplot as plt
from minimax import MiniMax
from two_player_games.games.dots_and_boxes import DotsAndBoxes, Player


SIZE = 4
TRIES = 100
START_DEPTH = 1
END_DEPTH = 4

SAVE_PATH = Path("results") / f"S{SIZE}"


def do_best_move(m: MiniMax, game: DotsAndBoxes, player: Player, depth: int):
    while game.get_current_player() == player:
        print(str(game))

        best_move = m.start_minimax(game.state, player, depth).move

        if best_move is None:
            break

        game.make_move(best_move)


def play_game(starting_player: Player, second_player: Player,
              starting_player_depth: int, second_player_depth: int) -> Player:
    game = DotsAndBoxes(SIZE, starting_player, second_player)
    m = MiniMax()

    while not game.is_finished():
        do_best_move(m, game, starting_player, starting_player_depth)

        if game.is_finished():
            break

        do_best_move(m, game, second_player, second_player_depth)

    print(str(game))

    return game.get_winner()


if __name__ == "__main__":
    player1 = Player("1")
    player2 = Player("2")

    for p1_depth in range(START_DEPTH, END_DEPTH + 1):
        for p2_depth in range(START_DEPTH, END_DEPTH + 1):
            wins = {}

            for i in range(TRIES):
                winner = None  # So first-player advantage doesn't affect results
                if i % 2 == 0:
                    winner = play_game(player1, player2, p1_depth, p2_depth)
                else:
                    winner = play_game(player2, player1, p2_depth, p1_depth)

                if winner is not None:
                    wins[winner.char] = wins.get(winner.char, 0) + 1
                else:
                    wins["Tie"] = wins.get("Tie", 0) + 1

            print(wins)

            plt.title(f"{TRIES} tries, P1 Depth: {p1_depth}, P2 Depth: {p2_depth}")

            plt.pie([
                    wins.get(player1.char, 0),
                    wins.get(player2.char, 0),
                    wins.get("Tie", 0)
                ],
                labels=[
                    f"Player {player1.char} Wins",
                    f"Player {player2.char} Wins",
                    "Ties"
                ])

            save_path = SAVE_PATH / f"T{TRIES}"
            save_path.mkdir(parents=True, exist_ok=True)

            plt.savefig(save_path / f"D1_{p1_depth}.D2_{p2_depth}.png")
            plt.clf()
