#!/usr/bin/env python3

import sys
import os
sys.path.append('bots')
from intelligent_bot import init, next_move, is_winning_move, check_winner, evaluate_board

def print_board(board):
    """Print the board in a readable format"""
    for row in board:
        print(' '.join(str(cell) for cell in row))
    print()

def test_winning_move():
    """Test if the bot can detect and make winning moves"""
    print("Testing winning move detection...")
    
    # Create a board where player 1 can win in one move
    board = [
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [1, 1, 1, 0, 0, 0, 0]  # Three in a row at bottom
    ]
    
    print("Board with potential win:")
    print_board(board)
    
    # Test winning move detection
    winning_col = is_winning_move(board, 3, 1)
    print(f"Column 3 is winning move for player 1: {winning_col}")
    
    # Test bot's move
    init(True, 4)  # Player 1
    move = next_move(board)
    print(f"Bot chose column: {move}")
    
    if move == 3:
        print("✅ Bot correctly identified winning move!")
    else:
        print("❌ Bot failed to identify winning move")

def test_blocking_move():
    """Test if the bot can detect and block opponent's winning moves"""
    print("\nTesting blocking move detection...")
    
    # Create a board where player 2 can win in one move
    board = [
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [2, 2, 2, 0, 0, 0, 0]  # Three in a row for player 2
    ]
    
    print("Board with opponent's potential win:")
    print_board(board)
    
    # Test bot's move (should block)
    init(True, 4)  # Player 1
    move = next_move(board)
    print(f"Bot chose column: {move}")
    
    if move == 3:
        print("✅ Bot correctly blocked opponent's winning move!")
    else:
        print("❌ Bot failed to block opponent's winning move")

def test_board_evaluation():
    """Test board evaluation function"""
    print("\nTesting board evaluation...")
    
    # Create a board with some pieces
    board = [
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [1, 0, 1, 0, 1, 0, 0]  # Some pieces for player 1
    ]
    
    print("Board for evaluation:")
    print_board(board)
    
    init(True, 4)  # Player 1
    score = evaluate_board(board)
    print(f"Board evaluation score: {score}")
    
    if score > 0:
        print("✅ Board evaluation working correctly!")
    else:
        print("❌ Board evaluation may have issues")

def test_winner_detection():
    """Test winner detection function"""
    print("\nTesting winner detection...")
    
    # Create a board with a winner
    board = [
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [1, 1, 1, 1, 0, 0, 0]  # Four in a row for player 1
    ]
    
    print("Board with winner:")
    print_board(board)
    
    winner = check_winner(board)
    print(f"Winner detected: {winner}")
    
    if winner == 1:
        print("✅ Winner detection working correctly!")
    else:
        print("❌ Winner detection failed")

def run_all_tests():
    """Run all tests"""
    print("Running comprehensive bot tests...")
    print("=" * 50)
    
    try:
        test_winning_move()
        test_blocking_move()
        test_board_evaluation()
        test_winner_detection()
        
        print("\n" + "=" * 50)
        print("✅ All tests completed successfully!")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    run_all_tests() 