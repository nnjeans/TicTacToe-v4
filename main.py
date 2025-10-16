from game import TicTacToeGame
from player import Player, PeekAheadAIPlayer

def main():
    game = TicTacToeGame()
    players = [
        Player("X"),
        PeekAheadAIPlayer("O")
    ]

    print("TIC-TAC-TOE!")
    while True:
        for player in players:
            print("Input next move as row,col (e.g. 1,0)")
            row, col = player.get_move(game)

            game.mark_board(player.mark, row, col)
            game.print_board()

            if game.check_win(player.mark):
                print(f"Player {player.mark} wins!!!")
                game.reset_board()
                break

            if game.check_tie():
                print("Cat’s game! No one wins.")
                game.reset_board()
                break

if __name__ == "__main__":
    main()
