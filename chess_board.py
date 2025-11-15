
import os
import sys

# Unicode chess pieces for better visualization
PIECES = {
    'white': {
        'king': '♔',
        'queen': '♕',
        'rook': '♖',
        'bishop': '♗',
        'knight': '♘',
        'pawn': '♙'
    },
    'black': {
        'king': '♚',
        'queen': '♛',
        'rook': '♜',
        'bishop': '♝',
        'knight': '♞',
        'pawn': '♟'
    }
}

# ANSI color codes for terminal colors
class Colors:
    """ANSI color codes for terminal output"""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    WHITE_BG = '\033[47m'  # Light gray/white background
    BLACK_BG = '\033[40m'  # Black background
    WHITE_TEXT = '\033[97m'  # Bright white text
    BLACK_TEXT = '\033[30m'  # Black text
    # High contrast colors for pieces
    WHITE_PIECE = '\033[94m'  # Bright blue for white pieces (visible on both backgrounds)
    BLACK_PIECE = '\033[91m'  # Bright red for black pieces (visible on both backgrounds)
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'


class ChessBoard:
    """Represents a chess board with pieces"""
    
    def __init__(self):
        """Initialize an empty chess board"""
        self.board = [[' ' for _ in range(8)] for _ in range(8)]
        self.setup_initial_position()
    
    def setup_initial_position(self):
        """Set up the board with pieces in their starting positions"""
        # Black pieces (top of board)
        self.board[0] = ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r']
        self.board[1] = ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p']
        
        # Empty squares in the middle
        for row in range(2, 6):
            self.board[row] = [' ' for _ in range(8)]
        
        # White pieces (bottom of board)
        self.board[6] = ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P']
        self.board[7] = ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']
    
    def get_piece_symbol(self, piece):
        """Convert piece notation to Unicode symbol"""
        if piece == ' ':
            return ' '
        
        is_white = piece.isupper()
        piece_type = piece.lower()
        
        color = 'white' if is_white else 'black'
        
        piece_map = {
            'k': 'king',
            'q': 'queen',
            'r': 'rook',
            'b': 'bishop',
            'n': 'knight',
            'p': 'pawn'
        }
        
        return PIECES[color][piece_map[piece_type]]
    
    def display(self):
        """Display the chess board in the terminal"""
        
        os.system('clear' if os.name != 'nt' else 'cls')
        
        print(f"\n{Colors.BOLD}{Colors.BLUE}    CHESS BOARD{Colors.RESET}\n")
        
        # Print column labels (a-h)
        print(f"   {Colors.BOLD}", end='')
        for col in range(8):
            print(f" {chr(97 + col)} ", end='')  # a-h
        print(f"{Colors.RESET}")
        
        # Print board with row numbers
        for row in range(8):
            print(f"{Colors.BOLD}{8 - row}{Colors.RESET} ", end='')
            
            for col in range(8):
                # Determine square color (light or dark)
                is_light = (row + col) % 2 == 0
                
                # Set background color
                bg_color = Colors.WHITE_BG if is_light else Colors.BLACK_BG
                
                # Get piece symbol
                piece = self.board[row][col]
                piece_symbol = self.get_piece_symbol(piece)
                
                # Set text color based on piece - use high contrast colors
                if piece != ' ':
                    # White pieces (uppercase) use blue, black pieces (lowercase) use red
                    # These colors are visible on both light and dark squares
                    text_color = Colors.WHITE_PIECE if piece.isupper() else Colors.BLACK_PIECE
                else:
                    # Empty squares use subtle colors
                    text_color = Colors.BLACK_TEXT if is_light else Colors.WHITE_TEXT
                
                # Print square with bold pieces for better visibility
                if piece != ' ':
                    print(f"{bg_color}{Colors.BOLD}{text_color} {piece_symbol} {Colors.RESET}", end='')
                else:
                    print(f"{bg_color}{text_color} {piece_symbol} {Colors.RESET}", end='')
            
            print(f" {Colors.BOLD}{8 - row}{Colors.RESET}")
        
        # Print column labels again (a-h)
        print(f"   {Colors.BOLD}", end='')
        for col in range(8):
            print(f" {chr(97 + col)} ", end='')
        print(f"{Colors.RESET}\n")
    
    def is_valid_position(self, row, col):
        """Check if the position is valid (0-7 for both row and col)"""
        return 0 <= row < 8 and 0 <= col < 8
    
    def move_piece(self, from_pos, to_pos):
        """
        Move a piece from one position to another
        
        Args:
            from_pos: Tuple (row, col) or string like "e2"
            to_pos: Tuple (row, col) or string like "e4"
        
        Returns:
            bool: True if move was successful, False otherwise
        """
        # Convert string notation to row/col if needed
        if isinstance(from_pos, str):
            from_pos = self.notation_to_position(from_pos)
        if isinstance(to_pos, str):
            to_pos = self.notation_to_position(to_pos)
        
        if from_pos is None or to_pos is None:
            return False
        
        from_row, from_col = from_pos
        to_row, to_col = to_pos
        
        # Validate positions
        if not (self.is_valid_position(from_row, from_col) and 
                self.is_valid_position(to_row, to_col)):
            return False
        
        # Check if there's a piece at the source
        if self.board[from_row][from_col] == ' ':
            return False
        
        # Move the piece
        piece = self.board[from_row][from_col]
        self.board[to_row][to_col] = piece
        self.board[from_row][from_col] = ' '
        
        return True
    
    def notation_to_position(self, notation):
        """
        Convert chess notation (e.g., "e4") to board position (row, col)
        
        Args:
            notation: String like "e4" (column letter, row number)
        
        Returns:
            Tuple (row, col) or None if invalid
        """
        if len(notation) != 2:
            return None
        
        col_char = notation[0].lower()
        row_char = notation[1]
        
        # Convert column (a-h -> 0-7)
        if col_char < 'a' or col_char > 'h':
            return None
        col = ord(col_char) - ord('a')
        
        # Convert row (1-8 -> 7-0, because row 1 is at the bottom)
        if row_char < '1' or row_char > '8':
            return None
        row = 8 - int(row_char)
        
        return (row, col)
    
    def position_to_notation(self, row, col):
        """
        Convert board position (row, col) to chess notation (e.g., "e4")
        
        Args:
            row: Row index (0-7)
            col: Column index (0-7)
        
        Returns:
            String like "e4"
        """
        if not self.is_valid_position(row, col):
            return None
        
        col_char = chr(ord('a') + col)
        row_num = 8 - row
        
        return f"{col_char}{row_num}"


def get_user_move():
    """Get move input from user"""
    print(f"{Colors.YELLOW}Enter your move (e.g., 'e2 e4' or 'quit' to exit):{Colors.RESET} ", end='')
    user_input = input().strip().lower()
    
    if user_input == 'quit' or user_input == 'q':
        return None, None
    
    parts = user_input.split()
    if len(parts) != 2:
        print(f"{Colors.YELLOW}Invalid format. Use: 'e2 e4'{Colors.RESET}")
        return None, None
    
    return parts[0], parts[1]


def main():
    """Main game loop"""
    board = ChessBoard()
    
    print(f"{Colors.GREEN}Welcome to Terminal Chess Board!{Colors.RESET}")
    print(f"{Colors.GREEN}Enter moves in standard notation (e.g., 'e2 e4'){Colors.RESET}")
    print(f"{Colors.GREEN}Type 'quit' to exit.{Colors.RESET}\n")
    input("Press Enter to start...")
    
    while True:
        board.display()
        
        from_pos, to_pos = get_user_move()
        
        if from_pos is None:
            print(f"\n{Colors.GREEN}Thanks for playing!{Colors.RESET}\n")
            break
        
        if board.move_piece(from_pos, to_pos):
            print(f"{Colors.GREEN}Move successful!{Colors.RESET}")
        else:
            print(f"{Colors.YELLOW}Invalid move. Try again.{Colors.RESET}")
        
        input("Press Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.GREEN}Game interrupted. Goodbye!{Colors.RESET}\n")
        sys.exit(0)
