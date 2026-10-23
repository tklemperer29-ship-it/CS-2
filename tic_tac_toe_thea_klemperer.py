#PLAN WORK, WORK PLAN
import random
'''
1. 3x3 grid 
2. 2 human players
3. enter names and generate random who goes first 
4. what do you wanna be X or O
5. where does player 1 wanna go ( create system of grid) 
6. check to see if someone won
	7. if grid [0][0] = = x
		and grid at [0][1] == x 
		and grid at [0][2] == x 
'''



def main():
    print("Welcome to Tic Tac Toe! Tic-tac-toe is a simple two-player game where players take turns marking spaces on a 3x3 grid with X or O, aiming to align three of their marks in a row")
    board = [["1","2","3"],["4","5","6"],["7","8","9"]]
    new_player_1 = []
    new_player_2 = []
    who_first(new_player_1, new_player_2)
    print_board(board)
    player_turn(new_player_1, new_player_2, board)




def who_first(new_player_1, new_player_2):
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


def player_turn(new_player_1, new_player_2, board):
    turns = 0

    while turns < 10:
        for i in range(0,10,2):
            position = input(f"On which number would you like to place your tolken {new_player_1}?: ")
            for item in board: 
                if position in item:
                    ind = item.index(position)
                    item[ind] = "X"
                elif position not in board:
                    print("Please enter a space that has not been taken yet")
                    continue 
            check_winner(board)
        for i in range(1,10,2):
            position = input(f"On which number would you like to place your tolken {new_player_2}?: ")
            for item in board:
                if position in item:
                    ind = board.index(position)
                    board[ind] =  "O"
                elif position not in board:
                    print("Please enter a space that has not been taken yet")
                    continue
        turns += 1

    


def check_winner(board):
    win = False
    if board[0][0] == "X" and board[0][1] == "X" and board[0][2] == "X":
        print("win")
        win = True

    elif board[1][0] == "X" and board[1][1] == "X" and board[1][2] == "X":
        print("win")
        win = True

    elif board[2][0] == "X" and board[2][1] == "X" and board[2][2] == "X":
        print("win")
        win = True

    elif board[0][0] == "X" and board[0][1] == "X" and board[0][2] == "X":
        print("win")
        win = True
    elif board[0][1] == "X" and board[1][1] == "X" and board[2][1] == "X":
        print("win")
        win = True

    elif board[0][2] == "X" and board[1][2] == "X" and board[2][2] == "X":
        print("win")
        win = True

    elif board[0][0] == "X" and board[1][1] == "X" and board[2][2] == "X":
        print("win")
        win = True

    elif board[0][2] == "X" and board[1][1] == "X" and board[2][0] == "X":
        print("win")
        win = True

    return win
#def check_draw(turns, win):
    #if turns > 8 :
    #and if  win = False:
#   return("tie")



def print_board(board):
    for row in range(0,3):
        for col in range(0,3):
            print(board[row][col],end = " ")
        print("\n")

main()