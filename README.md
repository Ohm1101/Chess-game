# ♟️ Chess Game

A Python-based chess game built with **Pygame** that features a complete chess implementation with move validation, piece management, and audio feedback.

## 🎮 Features

- **Full Chess Implementation**: Classic 8x8 chessboard with all standard chess pieces
- **Move Validation**: Intelligent move generation and validation for all piece types
- **Piece Management**: Complete piece creation and board state management
- **Visual Feedback**: 
  - Highlighted valid moves
  - Opponent capture squares
  - Selected piece highlighting
- **Audio Feedback**: 
  - Background music during gameplay
  - Move sound effects
  - Capture sound effects
- **Turn-based Gameplay**: Alternating turns between white and black pieces
- **FEN Notation Support**: Standard chess starting position via FEN notation

## 🛠️ Tech Stack

- **Language**: Python
- **GUI Framework**: Pygame
- **Board Representation**: FEN notation

## 📁 Project Structure

```
Chess-game/
├── chess.py                    # Main game class and game loop
├── board.py                    # Chess board representation and rendering
├── pieces.py                   # Piece definitions
├── pieces_creation.py          # Piece instantiation and management
├── ValidMoveGenerator.py       # Move validation logic
├── GenrateMoves.py            # Move generation for all piece types
├── spritesheet.py             # Sprite sheet handling for piece graphics
├── settings.py                # Game configuration (screen size, colors)
├── sounds.py                  # Audio management
├── Pieces.png                 # Chess piece sprite sheet
├── chess.jpg                  # Chess board image
├── audios/                    # Sound effects directory
└── __pycache__/               # Python cache directory
```

## 🚀 Getting Started

### Prerequisites

- Python 3.6+
- Pygame library

### Installation

1. Clone the repository:
```bash
git clone https://github.com/Ohm1101/Chess-game.git
cd Chess-game
```

2. Install dependencies:
```bash
pip install pygame
```

### Running the Game

```bash
python chess.py
```

## 🎯 How to Play

1. **Starting the Game**: Run `chess.py` to launch the game
2. **Selecting a Piece**: Click on a piece to select it
3. **Valid Moves**: 
   - Light highlighted squares show valid moves
   - Dark highlighted squares show pieces you can capture
4. **Making a Move**: Click on a highlighted square to move your piece
5. **Turns**: Pieces automatically alternate between White and Black players
6. **Exiting**: Press `Q` or close the window to exit

## 🎨 Game Controls

| Control | Action |
|---------|--------|
| **Mouse Click** | Select piece / Make move |
| **Q** | Quit game |
| **Window X** | Close game |

## 🔍 Key Components

### `chess.py`
The main game class that orchestrates:
- Game initialization and setup
- Event handling (mouse clicks, keyboard input)
- Move generation and validation
- Screen updates and rendering

### `ValidMoveGenerator.py`
Core move validation engine that ensures:
- All pieces follow their movement rules
- Moves don't leave the king in check
- Captures are properly handled

### `GenrateMoves.py`
Generates legal moves for all pieces on the board based on:
- Current board state
- Piece positions
- Player turn

### `board.py`
Manages the chess board including:
- Board rendering (8x8 grid)
- FEN notation parsing
- Board state updates
- Visual highlighting

### `pieces_creation.py`
Handles piece instantiation and setup based on FEN notation or custom positions.

## 🎵 Audio

The game includes audio effects for:
- Background music during gameplay
- Move confirmation sound
- Capture notification sound

Audio files should be placed in the `audios/` directory.

## ⚙️ Game Settings

Edit `settings.py` to customize:
- Screen dimensions (default: 600x600 pixels)
- Background color
- Other game parameters

## 🐛 Known Issues & Future Improvements

- Consider adding AI opponent functionality
- Implement castling, en passant, and pawn promotion moves
- Add move history/replay functionality
- Implement game save/load features
- Add difficulty levels for AI

## 🤝 Contributing

Contributions are welcome! Feel free to fork this repository and submit pull requests for any improvements.

## 📝 License

This project is open source and available for personal and educational use.

## 👨‍💻 Author

**Ohm1101** - [GitHub Profile](https://github.com/Ohm1101)

## 📧 Contact & Support

For questions or issues, please open an issue on the GitHub repository.

---

**Enjoy your chess game! ♔♕♖♗♘♙**
