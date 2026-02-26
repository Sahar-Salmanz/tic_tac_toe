<img src="./assets/tictactoe.png">


# Tic Tac Toe
A simple two-player Tic-Tac-Toe game played in the terminal, written in Python.


## How It Works
The game is built around a `TicTacToe` class that manages the board state, player turns, and win/draw detection. The board is represented as a 1-indexed list of 9 cells (positions 1–9), displayed as a 3×3 grid in the console.

```
X|O| 
-----
 |X|O
-----
 | |X
```


## Features
* __Random first player__: X or O is chosen at random to go first each game
* __Win detection__: checks all rows, columns, and diagonals after every move
* __Draw detection__: ends the game if the board fills with no winner
* __Input validation__: rejects already-occupied or out-of-range cells


## Requirements
Python 3.x  
No external dependencies


## Running the Game
```
python tictactoe.py
```


## Project Structure
```
tictactoe.py
│
├── TicTacToe (class)
│   ├── __init__()           # Initializes board and picks first player
│   ├── get_random_first_player()  # Randomly returns 'X' or 'O'
│   ├── show_board()         # Prints current board state
│   ├── swap_player_turn()   # Switches active player
│   ├── is_board_filled()    # Checks for a draw
│   ├── fix_spot()           # Places a player's mark on a cell
│   ├── has_player_won()     # Checks all win conditions
│   └── start()              # Main game loop
│
└── __main__                 # Entry point
```