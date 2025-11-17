# Create empty board as a 3x3 list of lists (nested lists)
board = [
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' ']
    ]

# Function to print the game board
def print_board(board):
    """
    Prints the current state of the game board.

    Args:
        board (list): A 3x3 list of lists containing 'X', 'O', or ' ' (empty string).

    Returns:
        None
    """
    
# ---|---|---
# ---|---|---
# ---|---|---

    for row in board:
        print(' | '.join(row)) 
        print('-' * 9)
        
def make_move(board, position, player_symbol):
    """
    Place the player's symbol on the board if the position is valid and empty.

    Args:
        board (list of lists): The current game board.
        position (int): The position number from 1 to 9 (left to right, top to bottom).
        player_symbol (str): The player's symbol ('X' or 'O').

    Returns:
        str/bool: True if move is valid and placed,
                  or message string if invalid.
    """
    # wrong move: Position must be between 1 and 9
    if position < 1 or position > 9:
        return False
    
    # Convert position (1–9) to row & column
    row= (position - 1) // 3
    col= (position - 1) % 3
    print(f"Position {position} corresponds to row {row}, column {col}.")
    
    # correct move
    if board[row][col] == ' ':
        board[row][col] = player_symbol
        return True
    else:
        return False


def check_win(board, player_symbol):
    """
    Checks if the given player has won.

    Args:
        board (list of lists): The current game board.
        player_symbol (str): Player's symbol.

    Returns:
        bool: True if the player has 3 in a row, False otherwise.
    """
    # --X-|---|--X-
    # ---|-X--|---
    # --X-|---|--O-
    # check all squares in row is the same
    for row in board: # 3 rows
        # true true true > and true
        # true false true > and false
        # true false false > or true
        if all(square == player_symbol for square in row):
            return True
    
    # check all squares in cols is the same
    for col in range(3): # 0 1 2
        if all(board[row][col] == player_symbol for row in range(3)): # 0 1 2
            return True
        
    # check all squares in diagonal is the same
    # i > 0 1 2
    if all(board[i][i] == player_symbol for i in range(3)) or all(board[2][2 - 2] == player_symbol for i in range(3)): # 0 1 2
        return True

    return False


def check_tie(board):
    """
    Checks if the game board is full with no winner.

    Args:
        board (list of lists): The current game board.

    Returns:
        bool: True if the game is tied, False otherwise.
    """
    # ---|---|---
    # ---|---|---
    # ---|---|---
    return all(all(square != ' ' for square in row) for row in board)

def main():  
    """
    Runs the Tic Tac Toe game loop.
    """
    board = [[' ', ' ', ' '],
            [' ', ' ', ' '],
            [' ', ' ', ' ']]
    # List of player symbols
    players = ['X', 'O']

    # players choose X or O
    player_choice= input('Player 1, Enter X or O: ').upper() # x X omar != Omar > S
    # Validate player choice
    while player_choice not in ['X', 'O']:
        player_choice= input('Enter X or O:').upper()

    current_player = 0 if player_choice == 'X' else 1
    """
    if player_choice == 'X':
        current_player = 0 # true 
    else:
        current_player = 1 # false
    """
    # X = player 1 > 0
    # O = player 2 > 1

    while True:
        print_board(board)
        # Get symbol of current player, convert 0 and 1 to 'X' and 'O'
        player_symbol = players[current_player]
        print(f"Player {player_symbol}! \nIt's your turn.")

        while True:
            try:
                # take position of symbol on board
                # float and integer (int) 
                # string (str)
                position = int(input("Enter position (1 to 9): "))
                # number = 5
                # strng = str(number)
                
                # check the validation of symbol on board
                if make_move(board, position, player_symbol):
                    break
                else:
                    print(f"Position {position} is already taken. Please choose another.")
                    
            except ValueError:
                print("Invalid position. Please choose a number between 1 and 9.")
                
        # check if the player has won
        if check_win(board, player_symbol):
            print_board(board)
            print(f"🎉 Player {player_symbol} wins!")
            break
        # check if the game is tied
        elif check_tie(board):
            print_board(board)
            print("It's a tie!")
            break
            
        # switch between two players : 0 1
        current_player = 1 - current_player

    # play again or not
    play_again= input("Do you want to play again? ( yes / no ): ").lower() # Yes yes ok
    while play_again not in ['yes', 'no']:
        play_again= input("Enter 'yes' or 'no").lower()

    if play_again == 'yes':
        print('call funcation main')
        main()
    else:
        print("Thank you for your time with us.")
    
if __name__ == "__main__":
    main()