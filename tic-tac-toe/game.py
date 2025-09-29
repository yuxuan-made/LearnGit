import numpy as np
from ai import TicTacToeAI

# Initialize the game board
# Advanced version: can have bigger board and different win conditions
default_size = 3 # Board size
default_win_condition = 3 # Number in a row needed to win

class TicTacToeGame:
    def __init__(self, 
                 size: int = default_size, 
                 win_condition: int = default_win_condition):
        """
        Initialize the game with a board size and win condition.
        Parameters:
            size (int): Size of the board (size x size).
            win_condition (int): Number in a row needed to win.
        """
        self.size = size
        self.win_condition = win_condition
        self.board = np.zeros((self.size, self.size), dtype=int)

    def print_board(self) -> None:
        """Print the current state of the board."""
        print()
        print("Current board:")
        n = self.size
        coord_width = len(str(n))
        header = " " * (coord_width+1)
        separator = "-" * (self.board.shape[1] * 4 - 1)
        print(header, separator) # Print separator line
        for i, row in enumerate(self.board): # Print each row
            print(f"{self.size - i:<{coord_width}}","| ",end="") # Align with column numbers
            print(" | ".join([' ' if x == 0 else ('X' if x == 1 else 'O') for x in row]),"|")
            print(header,separator) # Print separator line
        else: 
            header += " " * 2
            for col in range(n):
                header += f"{col+1:>{coord_width}}   " # Column numbers
            print(header)
            print()

    def check_winner(self, board: np.array) -> int:
        """Check the current state of the board for a winner or draw.
        Returns:
            int: 1 if X wins, 2 if O wins, 0 if draw, -1 if game continues.
        """
        # Check rows, columns, and diagonals for a win
        for i in range(self.size - self.win_condition + 1): # e.g. for 5x5 board with win_condition 4, check rows 0-1 and cols 0-1, and range(2) would generate [0,1]
            for j in range(self.size - self.win_condition + 1):
                sub_board = board[i:i+self.win_condition, j:j+self.win_condition] # Get the sub-board to check
                for player in [1, 2]:
                    # Check rows and columns
                    if np.any(np.all(sub_board == player, axis=0)) or np.any(np.all(sub_board == player, axis=1)):
                        return player
                    # Check diagonals
                    if np.all(np.diag(sub_board) == player) or np.all(np.diag(np.fliplr(sub_board)) == player):
                        return player
        if np.all(board != 0):  # Check for draw
            return 0
        return -1  # Game continues

    def make_move(self, player: int, row: int, col: int) -> bool:
        """Make a move on the board.
        Parameters:
            player (int): 1 for X, 2 for O.
            row (int): Row index (0-2).
            col (int): Column index (0-2).
        Returns:
            bool: True if move is valid, False otherwise.
        """

        if 0 <= row < self.size and 0 <= col < self.size and self.board[row, col] == 0:
            self.board[row, col] = player
            return True
        return False

    def reset_board(self) -> None:
        """Reset the board to the initial state."""
        self.board = np.zeros((self.size, self.size), dtype=int)
        print(f"Board reset to {self.size}x{self.size}.")

    def play_game(self) -> None:
        """Main function to play the game."""
        self.reset_board()
        ask_ai = input("Do you want to play against AI? (y/n): ").strip().lower() # Ask if playing against AI
        if ask_ai in ['y', 'yes', '1']:
            print("Playing against AI.")
            against_ai = True
        elif ask_ai in ['n', 'no', '0']:
            print("Playing against another human.")
            against_ai = False
        else:
            print("Invalid input, defaulting to playing against AI.")
            against_ai = True
        
        ai_player = None
        if against_ai:
            diff_input = input("Select AI difficulty - 1: Simple, 2: Advanced (minimax) (default 2): ").strip()
            if diff_input in ['1', '2']:
                difficulty = int(diff_input)
            else:
                print("Invalid input, defaulting to Advanced AI.")
                difficulty = 2

        if against_ai: # Ask who plays first
            play_x_or_o = input("Do you want to be X or O? (x/o): ").strip().lower()
            if play_x_or_o == 'x':
                ai_player = 2
            elif play_x_or_o.strip().lower() == 'o':
                ai_player = 1
            else:
                print("Invalid choice, defaulting to X.")
                ai_player = 2
            print(f"You are {'X' if ai_player == 2 else 'O'}, AI is {'O' if ai_player == 2 else 'X'}.")
        
        current_player = 1 # X starts first
        while True:
            self.print_board()
            
            if against_ai and current_player == ai_player:
                self.ai_move(current_player, difficulty)
            else: 
                try:
                    col, row = input(f"Player {'X' if current_player == 1 else 'O'}, enter your move in coord, seperate with space: ").split()
                    row, col = self.size - int(row), int(col)-1 # Convert to 0-indexed and match display orientation
                except ValueError:
                    print("Invalid input. Please enter 2 numbers between 0 and max column.")
                    continue
                if not self.make_move(current_player, row, col):
                    print("Invalid move. Try again.")
                    continue
            winner = self.check_winner(self.board)
            if winner != -1:
                self.print_board()
                if winner == 1:
                    print("Player X wins!")
                elif winner == 2:
                    print("Player O wins!")
                else:
                    print("It's a draw!")
                break
            current_player = 2 if current_player == 1 else 1 # Switch player, only when input is valid this line is reached

        play_again = input("Do you want to play again? (y/n): ").strip().lower()
        if play_again == 'y' or play_again == 'yes' or play_again == '1':
            self.play_game()

    def ai_move(self, player: int, difficulty: int) -> None:
        """Make a move for the AI player.
        Parameters:
            player (int): 1 for X, 2 for O.
        """
        ai = TicTacToeAI(player, self.size, self.win_condition)
        if difficulty == 1:
            row, col = ai.choose_move_random(self.board)
        elif difficulty == 2:
            row, col = ai.choose_move_minimax(self.board)
        if not self.make_move(player, row, col):
            raise ValueError("AI attempted an invalid move.")
        print(f"AI Player {'X' if player == 1 else 'O'} moved to ({col+1}, {self.size-row})")
        return

if __name__ == "__main__":
    size_input = input("Enter board size (default 3): ").strip()
    win_input = input("Enter win condition (default 3): ").strip()
    try:
        size = int(size_input) if size_input else 3
        win_condition = int(win_input) if win_input else 3
        if size < 3 or win_condition < 3 or win_condition > size:
            print("Invalid size or win condition. Using default values (size=3, win_condition=3).")
            size, win_condition = default_size, default_win_condition
    except ValueError:
        print("Invalid input. Using default values (size=3, win_condition=3).")
        size, win_condition = default_size, default_win_condition
    game = TicTacToeGame(size, win_condition)
    game.play_game()