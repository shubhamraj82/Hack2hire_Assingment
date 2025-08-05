# ConnectK Bot Implementation

This repository contains an intelligent ConnectK bot implementation that uses the minimax algorithm with alpha-beta pruning to make strategic moves.

## Bot Features

- **Minimax Algorithm**: Uses depth-limited search with alpha-beta pruning for efficient decision making
- **Winning Move Detection**: Automatically identifies and makes winning moves when available
- **Blocking Strategy**: Detects and blocks opponent's winning moves
- **Board Evaluation**: Sophisticated evaluation function that considers potential winning patterns
- **Performance Optimized**: Meets all tournament time constraints (init < 3s, next_move < 1s)

## Files

- `bots/intelligent_bot.py` - The main bot implementation
- `bots/ROLLNUMBER_bot.py` - Template for submission (rename with your roll number)
- `test_bot.py` - Simple test script
- `comprehensive_test.py` - Comprehensive functionality tests
- `performance_test.py` - Performance validation tests

## Testing

Run the tests to verify the bot works correctly:

```bash
# Basic functionality test
python3 test_bot.py

# Comprehensive tests
python3 comprehensive_test.py

# Performance tests
python3 performance_test.py
```

## Submission Instructions

1. **Rename the file**: Change `bots/ROLLNUMBER_bot.py` to `YOUR_ROLL_NUMBER_bot.py`
   - Example: If your roll number is 12345678, rename to `12345678_bot.py`

2. **Verify the bot works**: Run the tests to ensure everything functions correctly

3. **Submit the file**: Upload only the renamed bot file to the tournament submission form

## Bot Strategy

The bot implements the following strategy:

1. **Immediate Win**: If a winning move is available, make it
2. **Block Opponent**: If opponent can win next move, block it
3. **Strategic Search**: Use minimax with alpha-beta pruning to evaluate future positions
4. **Board Evaluation**: Score positions based on:
   - Winning positions (1000 points)
   - Near wins (100 points)
   - Good potential (50 points)
   - Some potential (10 points)

## Requirements Met

✅ **Python 3.11+ compatible**  
✅ **init() function** - Initializes bot with player ID and connect-k value  
✅ **next_move() function** - Returns column index for move  
✅ **Time constraints** - init < 3s, next_move < 1s  
✅ **Valid moves only** - Never selects full columns  
✅ **Proper naming** - Follows rollnumber_bot.py format  

## Algorithm Details

- **Search Depth**: Limited to 4 moves ahead for performance
- **Alpha-Beta Pruning**: Reduces search space for faster evaluation
- **Evaluation Function**: Considers horizontal, vertical, and diagonal patterns
- **Move Ordering**: Prioritizes center columns for better pruning

The bot is ready for tournament submission and should perform competitively against other implementations. 