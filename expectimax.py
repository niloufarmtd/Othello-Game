from board import Board
from utils import raiseNotDefined
import random

def expectimax(board, depth, maximizing_player, original_player_color, player_color):
    """
    Perform the Expectimax algorithm to evaluate and choose the optimal move in a two-player game.

    Expectimax is a variation of the minimax algorithm used in games of chance or imperfect information,
    where instead of choosing the best or worst move, it computes the expected value of a move based on
    possible outcomes.

    Parameters:
    -----------
    board : Board
        The current state of the game board. It should support methods such as `is_full`, `get_valid_moves`,
        and `place_disc`.
    depth : int
        The remaining depth to search. When the depth reaches 0, the algorithm stops searching further moves.
    maximizing_player : bool
        A flag to indicate whether the current node is for the maximizing player (True) or the opponent (False).
    player_color : str
        The color ('B' for black or 'W' for white) representing the player who is maximizing their score.

    Returns:
    --------
    best_move : tuple or None
        The best move for the maximizing player in the form (row, col). None is returned when calculating
        the expected value for the opponent's move.
    evaluation : float
        The evaluation score of the board from the perspective of the player using the `evaluate_board` function.

    Notes:
    ------
    - The function recursively explores possible moves down to the specified depth and evaluates the board using
      the `evaluate_board` function.
    - For the maximizing player, it selects the move that maximizes the evaluation score.
    - For the opponent, it calculates the expected value based on all valid moves.
    - The algorithm returns once the depth reaches 0 or if the board is full, in which case it evaluates the current
      board state.
    """
    oponent_color = 'B' if player_color == 'W' else 'W'
    evaluation_score = -float('inf') if maximizing_player else float('inf')

    if (depth == 0) or (board.is_full()) or not (board.get_valid_moves(player_color)):
        return (None, evaluate_board(board, original_player_color))
    
    valid_moves = board.get_valid_moves(player_color)

    avg = 0
    num_valid_moves = len(valid_moves)  
    
    best_move = tuple()
    
    for valid_move in valid_moves:

        next_board = copy_board(board)
        next_board.place_disc(*valid_move, player_color)

        _, val = expectimax(next_board, depth-1, 1-maximizing_player, original_player_color, oponent_color)

        avg += val

        if maximizing_player:
            if val > evaluation_score:
                best_move = valid_move
        else:
            if val < evaluation_score:
                best_move = valid_move
    
    avg = avg / num_valid_moves

    return best_move, avg


def evaluate_board(board, original_player_color):

    B_score, W_score = board.get_weighted_score()

    if original_player_color == 'W':
        return W_score - B_score
    else:
        return B_score - W_score

def copy_board(board):
    new_board = Board(board.size)
    new_board.board = [row[:] for row in board.board]
    return new_board
