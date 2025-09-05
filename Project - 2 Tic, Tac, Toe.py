def display(board):
    print(board[1], "|", board[2], "|", board[3])
    print("-", "|", "-", "|", "-")
    print(board[4], "|", board[5], "|", board[6])
    print("-", "|", "-", "|", "-")
    print(board[7], "|", board[8], "|", board[9])


def player_input():
    marker = ''
    while not (marker == 'X' or marker == 'O'):
        marker = input('Player 1: Do you want to be X or O? ').upper()

        if marker == 'X':
            return ('X', 'O')
        else:
            return ('O', 'X')


def place_marker(board, marker, position):
    board[position] = marker


def win_check(board, mark):
    return (
        (board[7] == mark and board[8] == mark and board[9] == mark) or  # top
        (board[4] == mark and board[5] == mark and board[6] == mark) or  # middle
        (board[1] == mark and board[2] == mark and board[3] == mark) or  # bottom
        (board[7] == mark and board[4] == mark and board[1] == mark) or  # left column
        (board[8] == mark and board[5] == mark and board[2] == mark) or  # middle column
        (board[9] == mark and board[6] == mark and board[3] == mark) or  # right column
        (board[7] == mark and board[5] == mark and board[3] == mark) or  # diagonal
        (board[9] == mark and board[5] == mark and board[1] == mark)     # diagonal
    )


import random

def choose_first():
    if random.randint(0, 1) == 0:
        return 'Player 2'
    else:
        return 'Player 1'


def space_check(board, position):
    return board[position] == ' '


def full_board_check(board):
    for i in range(1, 10):
        if space_check(board, i):
            return False
    return True


def player_choice(board):
    position = 0
    while position not in [1, 2, 3, 4, 5, 6, 7, 8, 9] or not space_check(board, position):
        position = int(input('Choose your next position (1-9): '))
    return position


def replay():
    Ch = input("Do you wish to play again [Y | N]? ").upper()
    if Ch == 'Y':
        return True
    elif Ch == 'N':
        return False
    else:
        print("I can't understand, please try again.")
        return replay()


# Joining all the functions!!
print("Welcome to Tic Tac Toe!")
rule = input("Do you wish to read the rules and working [Y | N]? ").upper()
if rule == "Y" or rule == "YES":
    print("\n|| ~ RULES ~ ||")
    print("1. Do not try to place your marker on already filled position.")
    print("2. It is requested to not reply anything else other than what is asked.")
    print("3. Turn by Turn place your markers in the positions.")

    print("\n|| ~ WORKING ~ ||")
    print("Here is how the display and positions work:")
    print('1', "|", '2', "|", '3')
    print("-", "|", "-", "|", "-")
    print('4', "|", '5', "|", '6')
    print("-", "|", "-", "|", "-")
    print('7', "|", '8', "|", '9')

while True:
    board = [' '] * 10

    pl1_mark, pl2_mark = player_input()
    turn = choose_first()
    print(turn, "will go first.")

    play_game = input('Are you ready to play [Y | N]? ').upper()
    if play_game == 'Y' or play_game == 'YES':
        game_on = True
    else:
        game_on = False

    while game_on:
        if turn == 'Player 1':
            # Player 1 turn
            display(board)
            position = player_choice(board)
            place_marker(board, pl1_mark, position)

            if win_check(board, pl1_mark):
                display(board)
                print('Congratulations! You have won the game!')
                game_on = False
            else:
                if full_board_check(board):
                    display(board)
                    print('The game is a draw!')
                    break
                else:
                    turn = 'Player 2'

        else:
            # Player 2 turn
            display(board)
            position = player_choice(board)
            place_marker(board, pl2_mark, position)

            if win_check(board, pl2_mark):
                display(board)
                print('Player 2 has won!')
                game_on = False
            else:
                if full_board_check(board):
                    display(board)
                    print('The game is a draw!')
                    break
                else:
                    turn = 'Player 1'

    if not replay():
        print("Thank you for trying out the game!")
        break
