# Tic-Tac-Toe AI

This repository contains two different AI implementations for playing Tic-Tac-Toe:

## Files

1. **tic_tac_toe_minimax.py** - Tic-Tac-Toe game with Minimax algorithm AI
   - Uses the Minimax algorithm for perfect play
   - The AI is unbeatable when playing optimally
   - Run with: `python3 tic_tac_toe_minimax.py`

2. **tic_tac_toe_qlearn.py** - Tic-Tac-Toe game with Q-Learning AI
   - Uses reinforcement learning (Q-Learning) 
   - The AI learns and improves over time
   - Run with: `python3 tic_tac_toe_qlearn.py`

## How to Play

Both games use the same interface:
- You play as 'X', the AI plays as 'O'
- Enter your moves as row,col coordinates (0-based)
- For example, to play in the center: `1,1`
- To play in the top-left corner: `0,0`

## Requirements

- Python 3.x
- No additional dependencies required
