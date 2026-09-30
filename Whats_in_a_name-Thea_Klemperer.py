"""
Program: Whats in a name
Author: Thea Klemperer
Bugs: only works for someone who has 3 names 
"""



# make a menu
import random 
name = input("What is your name? (only works for 3 names):")

def reverse_display(name):
    """"
    Description: Takes a full name and returns the name in reverse order.
    Parameters: name (str) - the full name to be reversed.
    Returns: the parts of the name in reverse order
    """
    name_list = name.split(" ")
    reversed_name = name_list[2], name_list[1], name_list[0]
    print(reversed_name)
    return(reversed_name)
    



def count_vowels(name):
    """
    Description:  Counts the total number of vowels (a, e, i, o, u) in a name, including both uppercase and lowercase vowels.
    Parameters: Name (str) - the name that will be checked for vowels.
    Returns:int - the total number of vowels in the name.
    """
    #what does it do ?It counts the vowels in a name and it counts how many of each vowel 
    #variables that contain the running count of how many of each vowel in in the name that was inputed
    a_count = 0
    e_count = 0
    i_count = 0
    o_count = 0
    u_count = 0
    #if done find a way to count y as vowel 
    vowel_count = 0
    index = 0                           #variable that keeps track of how many letters have been checked for vowels 
    while index < len(name):
        letter = name[index]
        for letter in name:
            if letter == "a" or letter == "A":              #if letter is a, gets added to a count variable and add one to index so it moves onto next letter 
                a_count = a_count + 1
                index = index + 1
            if letter == "e" or letter == "E":              #if letter is e, gets added to e count variable and add one to index so it moves onto next letter 
                e_count = e_count + 1
                index = index + 1
            if letter == "i"  or letter == "I":             #if letter is i, gets added to i count variable and add one to index so it moves onto next letter 
                i_count = i_count + 1
                index = index + 1
            if letter == "o" or letter == "O":              #if letter is o, gets added to o count variable and add one to index so it moves onto next letter 
                o_count = o_count + 1
                index = index + 1
            if letter == "u" or letter == "U":              #if letter is u, gets added to u count variable and add one to index so it moves onto next letter 
                u_count = u_count + 1
                index = index + 1
            else:                                           # if the letter is not one of these vowels, just add one to index so it moves onto next letter 
                index = index + 1
            vowel_count = a_count + e_count + i_count + o_count + u_count       #vowel count is the sum of all of the vowels 
    print(vowel_count)
    return(vowel_count)


def random_name(name):
    """
    Description:Takes a name, removes the spaces, and randomly scrambles all of the letters to create a new mixed-up name.
    Parameters: name (str) - the name whose letters will be randomly scrambled.
    Returns: str - the scrambled version of the name without spaces.

    """
    scrambled_name = ""                                     #variable to contain mixed up name 
    w_o_spaces = ""                                         # variable to contain the name withou spaces 
    split_name = name.split(" ")                            #varable to contain a list of each part of name being a different item in list 
    for human_name in split_name:
        w_o_spaces = w_o_spaces + human_name                #added each part of name to variable name without spaces so its all one big chunk with no spaces 
    
    while len(w_o_spaces) > 0:                              #while there are more than 0 characters in variable without spaces 
        random_index = random.randint(0, len(w_o_spaces) - 1)           #variable to find a random # between 0 and the length variable without spaces - 1
        scrambled_name = scrambled_name + w_o_spaces[random_index]      #add the letter whose index was the "random index" integer 
        w_o_spaces = w_o_spaces[:random_index] + w_o_spaces[random_index + 1:]      #

    print(scrambled_name)
    return(scrambled_name)
    


def return_first_name(name):    
    """
    Description: Takes a full name and returns only the first name.
    Parameters: name (str) - the full name that will be separated into parts.
    Returns: str - the first name.
    """    
    name_list = name.split(" ")
    print(name_list[0])
    return(name_list[0])



def return_middle_name(name):
    """
Description: Takes a full name and returns only the middle name.
Parameters: name (str) - the full name that will be separated into parts.
Returns: str - the middle name.
"""
    name_list = name.split(" ")
    if len(name_list) > 2:
        pass
    else:
        length = len(name_list) - 2
        return(name_list[length])



def return_last_name(name):
    """
    Description: Takes a full name and returns only the last name.
    Parameters: name (str) - the full name that will be separated into parts.
    Returns: str - the last name.
    """
    name_list = name.split(" ")
    length = len(name_list) - 1
    print(name_list[length])
    return(name_list[length])



def hyphen_in_lastname(name):
    """"
    Description: Checks if a name contains a hyphen and returns True if it does and False if it does not.
    Parameters: name (str) - the name that will be checked for a hyphen.
    Returns: Returns boolean - true if name contains hyphen, false if anything else
    """
    "-" == True
    name_letters = list(name)
    if "-" in name_letters:
        return True
    else:
        return False


def convert_to_lowercase(name):
    """
    Description: Converts all uppercase letters to lowercase  
    Parameters:name (str) - the name that will be converted to lowercase.
    Returns: str - the name with all uppercase letters converted to lowercase. 
    """
    output = ""
    letters = list(name)
    for letter in letters:
        num = ord(letter)
        if num >= 97 and num <= 122: 
            output= output+letter 
        elif num >= 65 and num <= 90:
            num = num + 32
            output = output + chr(num)
        else: 
            output = output + letter 
    print(output)
    return output




def menu(convert_to_lowercase,hyphen_in_lastname, return_last_name, return_middle_name, return_first_name, random_name, count_vowels, reverse_display ):
    """
    """
    call_func = input("please type in the number that corresponds with the function you would like to call. \n"
    "1. Take a full name and returns the name in reverse order. \n"
    "2. Counts the total number of vowels (a, e, i, o, u) in a name, including both uppercase and lowercase vowels. \n"
    "3. Takes a name, removes the spaces, and randomly scrambles all of the letters to create a new mixed-up name. \n"
    "4. Takes a full name and returns only the first name. \n"
    "5. Takes a full name and returns only the middle name. \n"
    "6. Takes a full name and returns only the last name. \n"
    "7. Checks if a name contains a hyphen and returns True if it does and False if it does not. \n"
    "8. Converts all uppercase letters to lowercase: ")
    if call_func == "1":
        reverse_display(name)
    if call_func == "2":
        count_vowels(name)
    if call_func == "3":
        random_name(name)
    if call_func == "4":
        return_first_name(name)
    if call_func == "5":
        return_middle_name(name)
    if call_func == "6":
        return_last_name(name)
    if call_func == "7":
        hyphen_in_lastname(name)
    if call_func == "8":
        convert_to_lowercase(name)
    else:
        print("Please enter valid response")
        pass

menu(convert_to_lowercase,hyphen_in_lastname, return_last_name, return_middle_name, return_first_name, random_name, count_vowels, reverse_display )


#def convert_to_uppercase

#def consonant_frequence(name):

    

    





# if extra time def hang_man(): 