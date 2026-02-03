import random
import os

# Clear screen (VS Code / Terminal)
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Display the game board
def display_board(board):
    clear_screen()
    print(board[7] + ' | ' + board[8] + ' | ' + board[9])
    print('--+---+--')
    print(board[4] + ' | ' + board[5] + ' | ' + board[6])
    print('--+---+--')
    print(board[1] + ' | ' + board[2] + ' | ' + board[3])

# Player chooses marker
def player_input():
    marker = ''
    while marker not in ['X', 'O']:
        marker = input("Player 1, choose X or O: ").upper()
    return marker, 'O' if marker == 'X' else 'X'

# Place marker
def place_marker(board, marker, position):
    board[position] = marker

# Win check
def win_check(board, mark):
    return ((board[7] == board[8] == board[9] == mark) or
            (board[4] == board[5] == board[6] == mark) or
            (board[1] == board[2] == board[3] == mark) or
            (board[7] == board[4] == board[1] == mark) or
            (board[8] == board[5] == board[2] == mark) or
            (board[9] == board[6] == board[3] == mark) or
            (board[7] == board[5] == board[3] == mark) or
            (board[9] == board[5] == board[1] == mark))

# Choose first
def choose_first():
    return "Player 1" if random.randint(0,1) == 0 else "Player 2"

# Space check
def space_check(board, position):
    return board[position] == ' '

# Board full check
def full_board_check(board):
    return ' ' not in board[1:]

# Player move
def player_choice(board):
    position = 0
    while position not in range(1,10) or not space_check(board, position):
        try:
            position = int(input("Choose a position (1-9): "))
        except:
            print("Enter a valid number (1-9)")
    return position

# Replay
def replay():
    return input("Play again? Yes or No: ").lower().startswith('y')

# ---------------- MAIN GAME ----------------
print("Welcome to Tic Tac Toe!")

while True:
    the_board = [' '] * 10
    player1_marker, player2_marker = player_input()
    turn = choose_first()
    print(turn + " will go first.")

    if not input("Ready to play? Yes or No: ").lower().startswith('y'):
        break

    game_on = True

    while game_on:
        if turn == "Player 1":
            display_board(the_board)
            pos = player_choice(the_board)
            place_marker(the_board, player1_marker, pos)

            if win_check(the_board, player1_marker):
                display_board(the_board)
                print("🎉 Player 1 wins!")
                game_on = False
            elif full_board_check(the_board):
                display_board(the_board)
                print("It's a draw!")
                break
            else:
                turn = "Player 2"

        else:
            display_board(the_board)
            pos = player_choice(the_board)
            place_marker(the_board, player2_marker, pos)

            if win_check(the_board, player2_marker):
                display_board(the_board)
                print("🎉 Player 2 wins!")
                game_on = False
            elif full_board_check(the_board):
                display_board(the_board)
                print("It's a draw!")
                break
            else:
                turn = "Player 1"

    if not replay():
        break
