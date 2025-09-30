from board import Board

def minimax(board, depth, maximizing_player, original_player_color, current_player_color,
                use_pruning=True, alpha = -float('inf'), beta = float('inf')):
    """
    Implements the Minimax algorithm to determine the best move for a player in an Othello game.

    Args:
        board (Board): The current game board.
        depth (int): The remaining depth to search in the game tree.
        maximizing_player (bool): A boolean indicating whether the current player is the maximizing player.
        player_color (str): The color of the current player ('B' for black, 'W' for white).

    Returns:
        tuple: A tuple containing the best move (row, col) and its evaluation score (int). 
               If no valid moves are available, returns (None, evaluation score).
    """

    oponent_color = 'B' if current_player_color=='W' else 'W'
    evaluation_score = -float('inf') if maximizing_player else float('inf')

    if (depth == 0) or (board.is_full()) or not (board.get_valid_moves(current_player_color)):
        return (None, evaluate_board(board, original_player_color))
    
    best_move = tuple()
    for valid_move in board.get_valid_moves(current_player_color):

        if use_pruning == True:
            if beta <= alpha:
                break 

        next_board = copy_board(board)
        next_board.place_disc(*valid_move, current_player_color)
        
        _, val = minimax(next_board, depth-1, 1-maximizing_player, original_player_color, oponent_color,
                            alpha=alpha, beta=beta)

        if maximizing_player:
            if val > evaluation_score:
                evaluation_score = val
                best_move = valid_move
            alpha = max(alpha, val)
        else:
            if val < evaluation_score:
                evaluation_score = val
                best_move = valid_move
            beta = min(beta, val)

    return best_move, evaluation_score

def evaluate_board(board, original_player_color):
    """
    Evaluates the current board state for a given player by comparing the scores.

    Args:
        board (Board): The current game board.
        player_color (str): The color of the player to evaluate the score for ('B' for black, 'W' for white).

    Returns:
        int: The difference between the player's score and the opponent's score.
             A positive value favors the player, and a negative value favors the opponent.
    """
    #Previous evaluation function
    #B_score, W_score = board.get_score()

    #New evaluation function
    B_score, W_score = board.get_weighted_score()

    if original_player_color == 'W':
        return W_score - B_score
    else:
        return B_score - W_score


def copy_board(board):
    """
    Creates a deep copy of the current board to simulate future moves without altering the original.

    Args:
        board (Board): The current game board to be copied.

    Returns:
        Board: A new Board object with the same state as the original.
    """
    new_board = Board(board.size)
    new_board.board = [row[:] for row in board.board]
    return new_board