#!/usr/bin/env python3

# Import our bot
import sys
import os
sys.path.append('bots')
from intelligent_bot import init, next_move

def print_board(board):
    """Print the board in a readable format"""
    for row in board:
        print(' '.join(str(cell) for cell in row))
    print()

def test_bot():
    """Test the bot with a simple scenario"""
    print("Testing Intelligent ConnectK Bot")
    print("=" * 40)
    
    # Initialize the bot as player 1
    init(True, 4)  # Player 1, Connect-4
    
    # Create a test board (6x7 grid)
    board = [
        [0, 0, 0, 0, 0, 0, 0],  # Top row
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0]   # Bottom row
    ]
    
    print("Initial board:")
    print_board(board)
    
    # Test the bot's move
    try:
        move = next_move(board)
        print(f"Bot chose column: {move}")
        
        # Make the move
        for row in range(len(board) - 1, -1, -1):
            if board[row][move] == 0:
                board[row][move] = 1
                break
        
        print("After bot's move:")
        print_board(board)
        
        print("✅ Bot test completed successfully!")
        
    except Exception as e:
        print(f"❌ Error testing bot: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_bot() 