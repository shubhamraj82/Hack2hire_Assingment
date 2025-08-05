import random
import time

# Global variables
my_id = None
opponent_id = None
connect_k = None
rows = None
cols = None

def init(isFirst, connectK):
    """Initialize the bot with game parameters"""
    global my_id, opponent_id, connect_k
    connect_k = connectK
    if isFirst:
        my_id = 1
        opponent_id = 2
    else:
        my_id = 2
        opponent_id = 1

def next_move(board):
    """Make the next move using minimax algorithm with alpha-beta pruning"""
    global rows, cols
    rows = len(board)
    cols = len(board[0])
    
    # Get valid columns (not full)
    valid_columns = [c for c in range(cols) if board[0][c] == 0]
    
    if not valid_columns:
        return 0  # Should never happen in a valid game
    
    # If only one move available, make it
    if len(valid_columns) == 1:
        return valid_columns[0]
    
    # Check for immediate win
    for col in valid_columns:
        if is_winning_move(board, col, my_id):
            return col
    
    # Check for opponent's immediate win (block it)
    for col in valid_columns:
        if is_winning_move(board, col, opponent_id):
            return col
    
    # Use minimax with alpha-beta pruning for deeper search
    best_score = float('-inf')
    best_move = valid_columns[0]
    
    for col in valid_columns:
        # Make the move
        new_board = make_move(board, col, my_id)
        # Get score for this move
        score = minimax(new_board, 4, False, float('-inf'), float('inf'))
        
        if score > best_score:
            best_score = score
            best_move = col
    
    return best_move

def minimax(board, depth, is_maximizing, alpha, beta):
    """Minimax algorithm with alpha-beta pruning"""
    # Terminal conditions
    if check_winner(board) == my_id:
        return 1000 + depth  # Prefer faster wins
    elif check_winner(board) == opponent_id:
        return -1000 - depth  # Prefer slower losses
    elif depth == 0 or is_board_full(board):
        return evaluate_board(board)
    
    valid_columns = [c for c in range(cols) if board[0][c] == 0]
    
    if is_maximizing:
        max_eval = float('-inf')
        for col in valid_columns:
            new_board = make_move(board, col, my_id)
            eval = minimax(new_board, depth - 1, False, alpha, beta)
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = float('inf')
        for col in valid_columns:
            new_board = make_move(board, col, opponent_id)
            eval = minimax(new_board, depth - 1, True, alpha, beta)
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval

def evaluate_board(board):
    """Evaluate the board position for the current player"""
    score = 0
    board_rows = len(board)
    board_cols = len(board[0])
    
    # Check horizontal, vertical, and diagonal lines
    for row in range(board_rows):
        for col in range(board_cols):
            if board[row][col] != 0:
                # Horizontal evaluation
                score += evaluate_line(board, row, col, 0, 1, board[row][col])
                # Vertical evaluation
                score += evaluate_line(board, row, col, 1, 0, board[row][col])
                # Diagonal evaluation (top-left to bottom-right)
                score += evaluate_line(board, row, col, 1, 1, board[row][col])
                # Diagonal evaluation (top-right to bottom-left)
                score += evaluate_line(board, row, col, 1, -1, board[row][col])
    
    return score

def evaluate_line(board, start_row, start_col, delta_row, delta_col, player):
    """Evaluate a line starting from a position in a given direction"""
    score = 0
    consecutive = 0
    empty_before = 0
    empty_after = 0
    board_rows = len(board)
    board_cols = len(board[0])
    
    # Use connect_k if available, otherwise default to 4
    k = connect_k if connect_k is not None else 4
    
    # Count consecutive pieces
    row, col = start_row, start_col
    while 0 <= row < board_rows and 0 <= col < board_cols and board[row][col] == player:
        consecutive += 1
        row += delta_row
        col += delta_col
    
    # Count empty spaces before
    row, col = start_row - delta_row, start_col - delta_col
    while 0 <= row < board_rows and 0 <= col < board_cols and board[row][col] == 0:
        empty_before += 1
        row -= delta_row
        col -= delta_col
    
    # Count empty spaces after
    row, col = start_row + consecutive * delta_row, start_col + consecutive * delta_col
    while 0 <= row < board_rows and 0 <= col < board_cols and board[row][col] == 0:
        empty_after += 1
        row += delta_row
        col += delta_col
    
    # Score based on consecutive pieces and potential
    if consecutive >= k:
        score = 1000  # Winning position
    elif consecutive == k - 1 and (empty_before > 0 or empty_after > 0):
        score = 100  # Near win
    elif consecutive == k - 2 and (empty_before > 0 and empty_after > 0):
        score = 50   # Good potential
    elif consecutive == k - 3 and (empty_before > 0 and empty_after > 0):
        score = 10   # Some potential
    
    # Adjust score based on player
    if player == my_id:
        return score
    else:
        return -score

def is_winning_move(board, col, player):
    """Check if dropping a piece in the given column results in a win"""
    board_rows = len(board)
    # Find the row where the piece would land
    for row in range(board_rows - 1, -1, -1):
        if board[row][col] == 0:
            # Make the move temporarily
            board[row][col] = player
            # Check if this creates a win
            if check_winner(board) == player:
                board[row][col] = 0  # Undo the move
                return True
            board[row][col] = 0  # Undo the move
            break
    return False

def make_move(board, col, player):
    """Make a move and return the new board state"""
    new_board = [row[:] for row in board]
    board_rows = len(board)
    for row in range(board_rows - 1, -1, -1):
        if new_board[row][col] == 0:
            new_board[row][col] = player
            break
    return new_board

def check_winner(board):
    """Check if there's a winner on the board"""
    board_rows = len(board)
    board_cols = len(board[0])
    
    # Use connect_k if available, otherwise default to 4
    k = connect_k if connect_k is not None else 4
    
    # Check horizontal
    for row in range(board_rows):
        for col in range(board_cols - k + 1):
            if all(board[row][col + i] == board[row][col] != 0 for i in range(k)):
                return board[row][col]
    
    # Check vertical
    for row in range(board_rows - k + 1):
        for col in range(board_cols):
            if all(board[row + i][col] == board[row][col] != 0 for i in range(k)):
                return board[row][col]
    
    # Check diagonal (top-left to bottom-right)
    for row in range(board_rows - k + 1):
        for col in range(board_cols - k + 1):
            if all(board[row + i][col + i] == board[row][col] != 0 for i in range(k)):
                return board[row][col]
    
    # Check diagonal (top-right to bottom-left)
    for row in range(board_rows - k + 1):
        for col in range(k - 1, board_cols):
            if all(board[row + i][col - i] == board[row][col] != 0 for i in range(k)):
                return board[row][col]
    
    return None

def is_board_full(board):
    """Check if the board is full"""
    board_cols = len(board[0])
    return all(board[0][col] != 0 for col in range(board_cols)) 