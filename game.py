class TicTacToeGame:
    def __init__(self):
        self.board = [
            ['_', '_', '_'],
            ['_', '_', '_'],
            ['_', '_', '_']
        ]
        self.num_of_marks = 0

    def get_available_spaces(self):
        available_spaces = []
        for row in range(3):
            for col in range(3):
                if self.board[row][col] == "_":
                    available_spaces.append((row, col))
        return available_spaces

    def mark_board(self, mark, row, col):
        self.board[row][col] = mark
        self.num_of_marks += 1

    def reset_board(self):
        for row in range(3):
            for col in range(3):
                self.board[row][col] = "_"
        self.num_of_marks = 0

    def print_board(self):
        for row in range(3):
            print(" ".join(self.board[row]))
        print()

    def position_is_valid(self, row, col):
        if row not in range(3) or col not in range(3):
            return False
        if self.board[row][col] != "_":
            return False
        return True

    def check_win(self, mark):
        VICTORY_PATHS = [
            # Horizontal
            [(0, 0), (0, 1), (0, 2)],
            [(1, 0), (1, 1), (1, 2)],
            [(2, 0), (2, 1), (2, 2)],
            # Vertical
            [(0, 0), (1, 0), (2, 0)],
            [(0, 1), (1, 1), (2, 1)],
            [(0, 2), (1, 2), (2, 2)],
            # Diagonal
            [(0, 0), (1, 1), (2, 2)],
            [(0, 2), (1, 1), (2, 0)]
        ]
        for path in VICTORY_PATHS:
            if all(self.board[r][c] == mark for r, c in path):
                return True
        return False

    def check_tie(self):
        return self.num_of_marks == 9
