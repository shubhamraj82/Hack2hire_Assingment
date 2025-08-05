#!/usr/bin/env python3

import sys
import os
import time
sys.path.append('bots')
from intelligent_bot import init, next_move

def test_init_performance():
    """Test that init function completes within 3 seconds"""
    print("Testing init function performance...")
    
    start_time = time.time()
    init(True, 4)  # Player 1, Connect-4
    end_time = time.time()
    
    duration = end_time - start_time
    print(f"Init function took {duration:.4f} seconds")
    
    if duration < 3.0:
        print("✅ Init function meets time requirement (< 3 seconds)")
        return True
    else:
        print("❌ Init function exceeds time requirement")
        return False

def test_next_move_performance():
    """Test that next_move function completes within 1 second"""
    print("\nTesting next_move function performance...")
    
    # Create a complex board state
    board = [
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [1, 2, 1, 2, 1, 0, 0]  # Some pieces at bottom
    ]
    
    init(True, 4)  # Player 1
    
    start_time = time.time()
    move = next_move(board)
    end_time = time.time()
    
    duration = end_time - start_time
    print(f"Next_move function took {duration:.4f} seconds")
    print(f"Bot chose column: {move}")
    
    if duration < 1.0:
        print("✅ Next_move function meets time requirement (< 1 second)")
        return True
    else:
        print("❌ Next_move function exceeds time requirement")
        return False

def test_multiple_moves():
    """Test multiple moves to ensure consistent performance"""
    print("\nTesting multiple moves performance...")
    
    board = [
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0]
    ]
    
    init(True, 4)
    
    total_time = 0
    num_moves = 5
    
    for i in range(num_moves):
        start_time = time.time()
        move = next_move(board)
        end_time = time.time()
        
        duration = end_time - start_time
        total_time += duration
        
        print(f"Move {i+1}: {duration:.4f}s, chose column {move}")
        
        # Make the move on the board
        for row in range(len(board) - 1, -1, -1):
            if board[row][move] == 0:
                board[row][move] = 1
                break
    
    avg_time = total_time / num_moves
    print(f"Average move time: {avg_time:.4f} seconds")
    
    if avg_time < 1.0:
        print("✅ Average move time meets requirement")
        return True
    else:
        print("❌ Average move time exceeds requirement")
        return False

def run_performance_tests():
    """Run all performance tests"""
    print("Running performance tests...")
    print("=" * 50)
    
    tests_passed = 0
    total_tests = 3
    
    if test_init_performance():
        tests_passed += 1
    
    if test_next_move_performance():
        tests_passed += 1
    
    if test_multiple_moves():
        tests_passed += 1
    
    print(f"\n{'='*50}")
    print(f"Performance tests: {tests_passed}/{total_tests} passed")
    
    if tests_passed == total_tests:
        print("✅ All performance tests passed!")
    else:
        print("❌ Some performance tests failed!")

if __name__ == "__main__":
    run_performance_tests() 