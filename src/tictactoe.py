import random


class TicTacToe:
    def __init__(self, ):
        """ Initialize the game board and randomly select the first player.
        """
        self.board = [' '] * 10 # 0th index is ignored
        self.player_turn = self.get_random_first_player()

    def get_random_first_player(self):
        """Randomly select the first player, either 'X' or 'O'.
        """
        return random.choice(['X', 'O'])

    def show_board(self):
        print('\n')
        print(self.board[1] + '|' + self.board[2] + '|' + self.board[3])
        print('-----')
        print(self.board[4] + '|' + self.board[5] + '|' + self.board[6])
        print('-----')
        print(self.board[7] + '|' + self.board[8] + '|' + self.board[9])
        print('\n')

    def swap_player_turn(self):
        """Switch the current player from 'X' to 'O' or vice versa.
        """
        self.player_turn = 'X' if self.player_turn == 'O' else 'O'
        return self.player_turn
    
    def is_board_filled(self):
        """Check if the game board is completely filled with no empty spaces.

        :return: True if the board is filled (no empty spaces), False otherwise.
        """
        return ' ' not in self.board[1:]
    
    def fix_spot(self, cell: int):
        """Fix a spot on the board for a given player.

        :param cell: The cell number (1-9) to fix.
        :param player: The player ('X' or 'O') to place in the cell.
        """
        self.board[cell] = self.player_turn

    def has_player_won(self, player: str) -> bool:
        """Check if the specified player has won the game by forming a winning combination.

        :param player: The player ('X' or 'O') to check for a win.
        :return: True if the player has won, False otherwise.
        """
        win_combination = [
            [1, 2, 3], [4, 5, 6], [7, 8, 9], # rows
            [1, 4, 7], [2, 5, 8], [3, 6, 9], # columns
            [1, 5, 9], [3, 5, 7] # diagonals
        ]
        for combination in win_combination:
            if all([self.board[cell] == player for cell in combination]):
                return True
        return False

    def start(self):
        """
        Start the Tic Tac Toe game loop.
        The game continues until a player wins or the board is filled, resulting in a draw.
        """
        while True:
            self.show_board()
            print(f'Player {self.player_turn} trun')
            cell = int(input('Enter cell number from 1 to 9: '))

            if self.board[cell] == ' ' and cell in range(1, 10):
                self.fix_spot(cell)

                if self.has_player_won(self.player_turn):
                    self.show_board()
                    print(f'Player {self.player_turn} won!')
                    break
                
                if self.is_board_filled():
                    self.show_board()
                    print('Draw!')
                    break 

                self.swap_player_turn()

            else:
                print("Invalid cell number")


# Test case
if __name__ == '__main__':
    game = TicTacToe()
    game.start()