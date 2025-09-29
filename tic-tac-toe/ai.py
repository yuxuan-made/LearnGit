import numpy as np
import random
# from game import TicTacToeGame

class TicTacToeAI:
    def __init__(self, player: int, size: int = 3, win_condition: int = 3):
        """
        Initialize the AI with the player number.
        Parameters:
            player (int): 1 for X, 2 for O.
        """
        self.player = player
        self.opponent = 2 if player == 1 else 1
        self.size = size
        self.win_condition = win_condition

    def find_winning_move(self, board: np.ndarray, player: int) -> tuple:
        """
        Find a winning move for the given player.
        Parameters:
            board (np.ndarray): Current game board.
            player (int): Player number (1 or 2).  
        Returns:
            tuple: (row, col) of winning move or None if no winning move.
        """
        for i in range(self.size):
            for j in range(self.size):
                if board[i, j] == 0: # Check empty cell
                    board[i, j] = player # Simulate move
                    if self.check_winner(board) == player: # Check if this move wins
                        board[i, j] = 0 # Undo move
                        return (i, j)
                    board[i, j] = 0 # Undo move
        return None # No winning move found
    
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
    
    def choose_move_random(self, board: np.ndarray) -> tuple:
        """
        Choose the best move for the AI.
        Parameters:
            board (np.ndarray): Current game board.
        Returns:
            tuple: (row, col) of the chosen move.
        """
        # Check for winning move
        winning_move = self.find_winning_move(board, self.player)
        if winning_move:
            return winning_move
        # Check for blocking opponent's winning move
        blocking_move = self.find_winning_move(board, self.opponent)
        if blocking_move:
            return blocking_move
        # Otherwise, choose a random available move
        available_moves = [(i, j) for i in range(self.size) for j in range(self.size) if board[i, j] == 0]
        return random.choice(available_moves) if available_moves else None
    def choose_move_minimax(self, board: np.ndarray) -> tuple: # use minimax algorithm
        """
        Choose the best move for the AI using minimax algorithm.
        Parameters:
            board (np.ndarray): Current game board.
        Returns:
            tuple: (row, col) of the chosen move.
        """
        def minimax(board: np.ndarray, depth: int, is_maximizing: bool, alpha: float, beta: float) -> int:
            """
            Minimax algorithm to evaluate board states.            
            Parameters:
                board (np.ndarray): Current game board.
                depth (int): Current depth in the game tree.
                is_maximizing (bool): True if maximizing player, False if minimizing.
            Returns:
                int: Score of the board state.
            """
            # How minimax works:
            # 1. Check for terminal state (win/loss/draw) and return score
            # 2. If maximizing player, try to maximize score
            # 3. If minimizing player, try to minimize score
            # 4. Recurse for all possible moves
            # 5. Return the best score found

            # add alpha-beta pruning:

            # Base case: check for terminal state
            score = self.check_winner(board) # Check current board state
            if score == self.player: # AI wins
                return 1000 - depth # Prefer quicker wins
            elif score == self.opponent:
                return depth - 1000 # Prefer to delay opponent's win
            elif score == 0:
                return 0
            
            if is_maximizing: # Maximizing player
                best_score = -float('inf') # Initialize best score for maximizing player
                for i in range(self.size): # Loop through all cells, find every possible move and their scores
                    for j in range(self.size):
                        if board[i, j] == 0:
                            board[i, j] = self.player # Simulate move
                            best_score = max(best_score, minimax(board, depth + 1, False, alpha, beta)) # Recurse, simulating next player who minimize the score, then take the max score
                            alpha = max(alpha, best_score)
                            board[i, j] = 0 # Undo move
                            if beta <= alpha: # Beta cut-off
                                break
                    if beta <= alpha: # Beta cut-off
                        break

            else: # Minimizing player
                best_score = float('inf')
                for i in range(self.size):
                    for j in range(self.size):
                        if board[i, j] == 0:
                            board[i, j] = self.opponent
                            best_score = min(best_score, minimax(board, depth + 1, True, alpha, beta))
                            beta = min(beta, best_score)
                            board[i, j] = 0
                            if beta <= alpha: # Alpha cut-off
                                break
                    if beta <= alpha: # Alpha cut-off
                        break

            return best_score
        
        best_value = -float('inf')
        alpha = -float('inf')
        beta = float('inf')
        move_set = {}
        for i in range(self.size): # start this process: simulate every possible move, get their minimax values, and choose the best one
            for j in range(self.size):
                if board[i, j] == 0:
                    board[i, j] = self.player
                    move_value = minimax(board, 0, False, alpha, beta)
                    board[i, j] = 0
                    move_set[(i, j)] = move_value
        # Choose the move with the highest minimax value
        # if multiple moves have the same value, choose randomly among them
        best_moves = [move for move, value in move_set.items() if value == max(move_set.values())]
        best_move = random.choice(best_moves) if best_moves else None
        # print(f"AI evaluated moves: {move_set}, chosen move: {best_move}")

        return best_move
