'''
Name: Thea Klemperer
Date: 11/30/2026
Project: Battleship Version 1
Description: This program allows a player to play Battleship against a computer. Both place 10 ships on a 5x5 board and take turns trying to hit each other's ships. The boards are updated after strikes.
'''
import random

computer_board = [["01","02","03","04","05"],["06","07","08","09","10"],["11","12","13","14","15"],["16","17","18","19","20"],["21","22","23","24","25"]]
board = [["01","02","03","04","05"],["06","07","08","09","10"],["11","12","13","14","15"],["16","17","18","19","20"],["21","22","23","24","25"]]
strike_board = [["01","02","03","04","05"],["06","07","08","09","10"],["11","12","13","14","15"],["16","17","18","19","20"],["21","22","23","24","25"]]


def main():
    '''
    Description: Expalins the game, places the computer's ships, collects the player's name, allows player to place their ships, and begins the game.
    Args: None
    Return: VOID
    Raises: None
    '''
    print("Welcome to Battleship!" \
    "You and the computer each have 10 ships. " \
    "Take turns striking locations on the opposing board. " \
    "An explosion represents a hit, and an X represents a miss. " \
    "The goal is to sink all of your opponent's ships.")
    computer_place_ships(computer_board)
    player = input("What is your name?: ")
    print_board(board)
    place_ships1(board,player) 
    print_board(board)
    turns(player_turn, computer_turn)

def turns(player_turn,computer_turn):
    '''
    Description: Alternates between the player's turn and the computer's turn using a counter. The player goes on even-numbered turns and the computer goes on odd-numbered turns.
    Args:
        player_turn (function): Executes the player's turn.
        computer_turn (function): Executes the computer's turn.
    Return: VOID
    Raises: None
    '''
    turns = 0 
    while turns <= 30:
        if turns % 2 == 0:
            player_turn(computer_board, strike_board, print_strike_board)
            turns += 1
        else:
            computer_turn(board)
            turns += 1

def computer_turn(board):
    '''
    Description: Randomly selects a location on the player's board that has not previously been struck. Determines whether the computer has hit or missed a ship, updates the player's board, and displays the updated board.
    Args: board (list): A nested list representing the player's board.
    Return: VOID
    Raises: None
    '''
    strike = random.randint(1,25)
    if strike >= 10:
        strike = "0" + str(strike)
        for row in range(len(strike_board)):                    #goes through each list of strike board
            for col in range(len(strike_board[row])):           #goes through whats in each list of strike board
                if strike_board[row][col] == strike:            #starts loop when the program has found where the strke is on the strike_board
                    if board[row][col] == "🚢":                 # if where the person has hit is a ship, 
                        board[row][col] = "💥"           #put an explosion in place of the ship 
                        print("Computer Hit!")
                        print("Updated Player Board:")
                        print_board(board)
                else:
                    strike_board[row][col] = "❌"
                    print("Computer Missed!")
                    print("Updated Player Board:")
                    print_board(board)


def player_turn(computer_board, strike_board, print_strike_board):
    '''
    Description: Displays the player's strike board and asks the player to select a location to attack. Compares the selected location to the computer's board to determine whether the player has hit or missed a ship. Updates the strike board accordingly.
    Args:
        computer_board (list): A nested list containing the computer's ship locations.
        strike_board (list): A nested list recording the player's previous hits and misses.
        print_strike_board (function): Displays the player's strike board.
    Return: VOID
    Raises: None
    '''
    print("Your Board:")
    print_board(board)
    print_strike_board(strike_board)
    strike = input("Where would you like to strike?: ")
    if len(strike) == 1:
        strike = "0" + strike
    for row in range(len(strike_board)):                    #goes through each list of strike board
        for col in range(len(strike_board[row])):           #goes through whats in each list of strike board
            if strike_board[row][col] == strike:            #starts loop when the program has found where the strke is on the strike_board
                if computer_board[row][col] == "🚢":        # if the same location on computer board is a ship,
                    strike_board[row][col] = "💥"           #put an explosion on strike_board in place of the ship 
                    print("Hit!")
                else:
                    strike_board[row][col] = "❌"
                    print("Miss!")

def place_ships1(board,player):
    '''
    Description: Generates ten unique random numbers between 1 and 25. Searches the computer's board for the corresponding locations and replaces them with ships.
    Args: computer_board (list): A nested list representing the computer's board.
    Return: list containing the updated computer board.
    Raises: None
    '''
    ships = "🚢"
    coordinates = input(f"On what number would you like to place your ships {player}? You have 10 ships, please separate your numbers with a comma: ")

    numbers = coordinates.split(",")
    if len(numbers) >= 11 or len(numbers) <= 9: 
        print("invalid number of ships please enter 10 ship locations")
    else: 
        for number in numbers:
            stop = False 
            for row in board:                                                           #iderate through lists in board
                for col in range(len(row)):                                             # go through every variable in row 
                    if str(row[col]) == str(number):                                    # makes both variable number and the coordinate strings and seees if they match 
                        row[col] = ships  
                        stop = True
                        break
                    if stop == True:
                        break
        return board  

def computer_place_ships(computer_board):
    '''
    Description: Uses nested loops to display the player's strike board as a five-by-five grid, showing previous hits, misses, and available strike locations.
    Args: strike_board (list): A nested list recording the player's attacks on the computer.
    Return: VOID
    Raises: None
    '''
    randint_list = random.sample(range(1,26),10) # generates 10 random numbers between 1-25
    for number in randint_list:
        for row in computer_board:                                                           #iderate through lists in board
            for col in range(len(row)):                                             # go through every variable in row 
                if str(row[col]) == str(number) or str(row[col]) == "0" + str(number):                                    # makes both variable number and the coordinate strings and seees if they match 
                    row[col] = "🚢"                                                # if they are the same then make it a ship
        return computer_board

def print_strike_board(strike_board):
    '''
    Description: Uses nested loops to display the player's strike board as a five-by-five grid, showing previous hits, misses, and available strike locations.
    Args: strike_board (list): A nested list representing the player's strike board.
    Return: VOID
    Raises: None
    '''
    for row in range(0,5):
        for col in range(0,5):
            print(strike_board[row][col],end = " ")
        print("\n")
def print_board(board):
    '''
    Description: Uses nested loops to display the player's board as a five-by-five grid, showing ship locations, hits, misses, and remaining numbered locations.
    Args: board (list): A nested list representing the player's board.
    Return: VOID
    Raises: None
    '''
    for row in range(0,5):
        for col in range(0,5):
            print(board[row][col],end = " ")
        print("\n")

main()
