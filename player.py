import random
from game import TicTacToeGame

class Player:
    def __init__(self, mark):
        self.mark = mark

    def get_move(self, game):
        while True:
            try:
                move = input("Enter your move (row,col): ")
                row, col = map(int, move.split(","))
                if game.position_is_valid(row, col):
                    return row, col
                else:
                    print("Invalid input, try again")
            except ValueError:
                print("Invalid input, try again")


class AIRandomPlayer(Player):
    def get_move(self, game):
        available = game.get_available_spaces()
        return random.choice(available) if available else (0, 0)


class PeekAheadAIPlayer(Player):
    def get_move(self, game):
        available = game.get_available_spaces()

        # 1. Win if possible
        for row, col in available:
            game.board[row][col] = self.mark
            if game.check_win(self.mark):
                game.board[row][col] = "_"
                return row, col
            game.board[row][col] = "_"

        # 2. Block opponent
        opponent = "O" if self.mark == "X" else "X"
        for row, col in available:
            game.board[row][col] = opponent
            if game.check_win(opponent):
                game.board[row][col] = "_"
                return row, col
            game.board[row][col] = "_"

        # 3. Take center if free
        if (1, 1) in available:
            return (1, 1)

        # 4. Take a corner if free
        for corner in [(0, 0), (0, 2), (2, 0), (2, 2)]:
            if corner in available:
                return corner

        # 5. Otherwise random
        return random.choice(available)
