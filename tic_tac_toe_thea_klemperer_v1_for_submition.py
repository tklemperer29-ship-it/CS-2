import random


def main():
    '''
    Description: uses other functions to put together steps of tic tac toe
    Args: VOID
    Return: VOID
    Raises: None 
    ERROR TYPE: Game will continue if you enter anything  but "no"
    '''
    while True: 
        print("Welcome to Tic Tac Toe! Tic-tac-toe is a simple two-player game where players take turns marking spaces on a 3x3 grid with X or O, aiming to align three of their marks in a row")
        board = [["1","2","3"],["4","5","6"],["7","8","9"]]
        new_player_1, new_player_2 = who_first()
        print_board(board)
        player_turn(new_player_1, new_player_2, board)

        
        answer = input("Would you like to play again? (yes/no): ")
        if answer == "no":
            print("Thanks for playing!")
            break




def who_first():
    '''
    Description: Determines who goes first in the game of TTT
    Args: VOID
    Return: Arg1: (String) new_player_1 
    Return: Arg2: (String) new_player_2 
    Raises: None
    '''
    player_1 = input("enter your name player 1: ")
    player_2 = input("enter your name player 2: ")
    players = []
    players.append(player_1)
    players.append(player_2)
    new_player_1 = random.choice(players) 
    players.remove(new_player_1)
    print(f"{new_player_1} you are X, you will go first.")
    new_player_2 = players[0]
    print(f"{new_player_2} you are O, you will go second.")
    return new_player_1, new_player_2


def player_turn(new_player_1, new_player_2, board):
    '''
    Descrition: Places tolken where player desires 
    Args1: (String) new_player_1
    Args2: (String) new_player_2 
    Arg3: (String) board 
    Return: VOID
    Raises: None 
    '''
    turns = 0

    while turns < 9:
        if turns % 2 == 0:
            while True:
                position = input(f"On which number would you like to place your tolken {new_player_1}?: ")
                valid_move = False
                
                for row in board:
                    if position in row:
                        ind = row.index(position)
                        row[ind] = "X"
                        valid_move = True

                if valid_move == True:
                    break
                else:
                    print("Please enter a space that has not been taken yet")
                    

        else:
            while True:
                position = input(f"On which number would you like to place your tolken {new_player_2}?: ")
                valid_move = False
                for row in board:
                    if position in row:
                        ind = row.index(position)
                        row[ind] =  "O"
                        valid_move = True
                if valid_move == True:
                    break
                else:
                    print("Please enter a space that has not been taken yet")
        print_board(board)
        if check_winner(board,turns) == True:
            if turns % 2 == 0:
                print(f"Congrats {new_player_1}, you won!")
            else:
                print(f"Congrats {new_player_2}, you won!")
            break

        if turns == 8:
            print("It's a tie!")
            break

        turns += 1

    


def check_winner(board, turns):
    '''
    Description: 
    Args1: (String), board 
    Args2:  (Int), turns 
    Returns: win (Boolean)
    Raises: None 
    '''
    win = False
    if turns % 2 == 0:
        tolken = "X"
    else:
        tolken = "O"

    if board[0][0] == tolken and board[0][1] == tolken and board[0][2] == tolken:
        print("win")
        win = True

    elif board[1][0] == tolken and board[1][1] == tolken and board[1][2] == tolken:
        print("win")
        win = True

    elif board[2][0] == tolken and board[2][1] == tolken and board[2][2] == tolken:
        print("win")
        win = True
    elif board[0][0] == tolken and board[1][0] == tolken and board[2][0] == tolken:
        print("win")
        win = True
    elif board[0][1] == tolken and board[1][1] == tolken and board[2][1] == tolken:
        print("win")
        win = True

    elif board[0][2] == tolken and board[1][2] == tolken and board[2][2] == tolken:
        print("win")
        win = True

    elif board[0][0] == tolken and board[1][1] == tolken and board[2][2] == tolken:
        print("win")
        win = True

    elif board[0][2] == tolken and board[1][1] == tolken and board[2][0] == tolken:
        print("win")
        win = True

    return win


def check_draw(turns, win):
    '''
    Descrition: Checks board for a draw 
    Arg1: (int) win
    Arg2: (int) turns 
    Return: Arg3: tie (string)
    Raises: None 
    '''
    if turns == 8 and win == False:
        return("tie")




def print_board(board):
    '''
    Description: displays board 
    Args: board (string)
    Return: VOID 
    Raises: None 

    '''
    for row in range(0,3):
        for col in range(0,3):
            print(board[row][col],end = " ")
        print("\n")

main()
