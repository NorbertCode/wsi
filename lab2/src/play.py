
from minimax import MiniMax
from two_player_games.games.dots_and_boxes import DotsAndBoxes, DotsAndBoxesMove, Player


def do_best_move(m: MiniMax, game: DotsAndBoxes, player: Player, depth: int):
    while game.get_current_player() == player:
        print(str(game))

        best_move = m.start_minimax(game.state, player, depth).move

        if best_move is None:
            break

        game.make_move(best_move)


def user_move(game: DotsAndBoxes, player: Player):
    while game.get_current_player() == player:
        try:
            print(str(game))

            connection = ""
            row = ""
            column = ""

            while connection != "v" and connection != "h":
                connection = input("Input connection type (v/h) ")

            while not row.isnumeric():
                row = input("Input row: ")

            while not column.isnumeric():
                column = input("Input column: ")

            loc = (int(row), int(column)) if connection == "v" else (int(column), int(row))
            move = DotsAndBoxesMove(connection, loc)

            game.make_move(move)

            if game.is_finished():
                break

        except ValueError:
            pass


if __name__ == "__main__":
    player1 = Player("1")
    player2 = Player("2")

    game_size = ""
    while not game_size.isnumeric():
        game_size = input("Enter game size: ")

    difficulty = ""
    while not difficulty.isnumeric():
        difficulty = input("Enter game difficulty: ")
    depth = int(difficulty)

    user_input = input("Do you wish to start? (Y/n) ")
    user_starts = True if user_input == "Y" or user_input == "" else False

    game = DotsAndBoxes(int(game_size), player1, player2)
    m = MiniMax()

    if user_starts:
        user_move(game, player1)

    while not game.is_finished():
        do_best_move(m, game, player2 if user_starts else player1, depth)

        if game.is_finished():
            break

        user_move(game, player1 if user_starts else player2)
        print(game.is_finished())

    if game.get_winner() is not None:
        print(f"Winner is {game.get_winner().char}")
    print("Tie")
