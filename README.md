# Terminal Chess Board

A beginner-friendly chess board application for the Linux terminal. This project helps you learn chess notation and interact with a chess board using simple terminal commands.

## Features

- 🎨 Beautiful colored chess board display in the terminal
- ♟️ Unicode chess pieces for clear visualization
- 📝 Standard chess notation (e.g., e2 e4)
- 🎯 Simple and intuitive interface
- 📚 Perfect for Linux beginners

## Requirements

- Python 3.6 or higher
- Linux terminal (or any terminal that supports ANSI colors)
- No additional packages required (uses only Python standard library)

## Installation

1. Make sure Python 3 is installed:
   ```bash
   python3 --version
   ```

2. Make the script executable (optional):
   ```bash
   chmod +x chess_board.py
   ```

## Usage

### Running the Program

You can run the chess board in two ways:

**Method 1: Direct execution (if made executable)**
```bash
./chess_board.py
```

**Method 2: Using Python**
```bash
python3 chess_board.py
```

### How to Play

1. **Starting the game**: Run the script and press Enter when prompted.

2. **Making moves**: Enter moves using standard chess notation:
   - Format: `[from] [to]`
   - Example: `e2 e4` (moves the pawn from e2 to e4)
   - Example: `g1 f3` (moves the knight from g1 to f3)

3. **Chess Notation Guide**:
   - Columns are labeled **a-h** (left to right)
   - Rows are numbered **1-8** (bottom to top)
   - White pieces start at rows 7-8 (bottom)
   - Black pieces start at rows 0-1 (top)

4. **Exiting**: Type `quit` or `q` to exit the game.

### Piece Notation

- **Uppercase letters** = White pieces
- **Lowercase letters** = Black pieces
- **K/k** = King
- **Q/q** = Queen
- **R/r** = Rook
- **B/b** = Bishop
- **N/n** = Knight
- **P/p** = Pawn

## Example Game Session

```
    CHESS BOARD

    a  b  c  d  e  f  g  h
8  ♜  ♞  ♝  ♛  ♚  ♝  ♞  ♜  8
7  ♟  ♟  ♟  ♟  ♟  ♟  ♟  ♟  7
6                                   6
5                                   5
4                                   4
3                                   3
2  ♙  ♙  ♙  ♙  ♙  ♙  ♙  ♙  2
1  ♖  ♘  ♗  ♕  ♔  ♗  ♘  ♖  1
    a  b  c  d  e  f  g  h

Enter your move (e.g., 'e2 e4' or 'quit' to exit): e2 e4
```

## Learning Resources

This project is designed to help you learn:
- Basic Linux terminal usage
- Python programming basics
- Terminal color codes (ANSI)

## Project Structure

```
Chessinterm/
├── chess_board.py    # Main chess board application
└── README.md         # This file
```

## Troubleshooting

**Problem**: Colors don't display correctly
- **Solution**: Your terminal might not support ANSI colors. Try using a different terminal emulator.

**Problem**: "Permission denied" when running `./chess_board.py`
- **Solution**: Make the file executable with `chmod +x chess_board.py` or use `python3 chess_board.py`

**Problem**: Python not found
- **Solution**: Install Python 3: `sudo apt install python3` (Ubuntu/Debian) or `sudo yum install python3` (CentOS/RHEL)

## Next Steps

Once you're comfortable with this basic version, you could enhance it by:
- Adding move validation (check if moves are legal)
- Implementing game rules (check, checkmate, etc.)
- Adding a simple AI opponent
- Saving/loading games
- Adding move history

## License

This is a beginner-friendly educational project. Feel free to modify and learn from it!

## Contributing

This is a learning project. Experiment, modify, and have fun! 🎉

