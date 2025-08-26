"""
File: jmps_and_hlts.py
Author: Christian Wilkins
Date: 3/26/2024
Section: 42
E-mail: cwilkin2@umbc.edu
Description:
    This is a program similar to snakes and ladders based on the user's choice of board length and seed.
"""

import random

GRID_WIDTH = 8
GRID_HEIGHT = 3
DICE_SIDES = 6


def generate_random_map(length, the_seed=0):
    """
    This function intakes the length and seed if provided, and creates a random    ly generated list from a set group of messages
    :param length - the length of the map
    :param the_seed - the seed of the map
    :return: a randomly generated map based on a specific seed, and length.
    """
    #checks if there is a seed
    if the_seed:
        random.seed(the_seed)
    map_list = []
    #creates a random list with set group of messages
    for _ in range(length - 2):
        random_points = random.randint(1, 100)
        random_position = random.randint(0, length - 1)
        map_list.append(random.choices(['nop', f'add {random_points}', f'sub {random_points}', f'mul {random_points}', f'jmp {random_position}', 'hlt'], weights=[5, 2, 2, 2, 3, 1], k=1)[0])
    return ['nop'] + map_list + ['hlt']


def make_grid(table_size):
    """
    This function intakes the size of the table based on the user_input and generate_random_map
    then it outputs a blank grid that can be filled afterwards
    :param table_size: this needs to be the length of the map
    :return: returns a display grid that you can then modify with fill_grid_square (it's a 2d-grid of characters)
    """
    floating_square_root = table_size ** (1 / 2)
    int_square_root = int(floating_square_root) + (1 if floating_square_root % 1 else 0)
    table_height = int_square_root

    #creates a visible grid
    if int_square_root * (int_square_root - 1) >= table_size:
        table_height -= 1
    the_display_grid = [[' ' if j % GRID_WIDTH else '*' for j in range(GRID_WIDTH * int_square_root + 1)]
                        if i % GRID_HEIGHT else ['*' for j in range(GRID_WIDTH * int_square_root + 1)]
                        for i in range(table_height * GRID_HEIGHT + 1)]
    return the_display_grid


def fill_grid_square(display_grid, size, index, message):
    """
    This function will intake the grid and its size
    the function will then input a message based on what was created from generate_random_map
    at each element of the total list based on the index
    :param display_grid:  the grid that was made from make_grid
    :param size:  this needs to be the length of the total map, otherwise you may not be able to place things correctly.
    :param index: the index of the position where you want to display the message
    :param message: the message to display in the square at position index, separated by line returns.
    """
    floating_square_root = size ** (1 / 2)
    int_square_root = int(floating_square_root) + (1 if floating_square_root % 1 else 0)
    table_row = index // int_square_root
    table_col = index % int_square_root

    if table_row % 2 == 0:
        column_start = GRID_WIDTH * table_col
    else:
        column_start = GRID_WIDTH * (int_square_root - table_col - 1)

    #puts the message and integer into each box of the display
    for r, message_line in enumerate(message.split('\n')):
        for k, c in enumerate(message_line):
            display_grid[GRID_HEIGHT * table_row + 1 + r][column_start + 1 + k] = c


def roll_dice():
    """
    Call this function once per turn
    It outputs a random integer based on the number of sides a dice has
    :return: returns the dice roll
    """
    #chooses a random integer based on DICE_SIDES
    return random.randint(1, DICE_SIDES)


def jmp_command(end_location):
    """
    This function will change the current position to the new location
    :param end_location: This needs to be an integer of the location that will be jumped to
    :return: Returns the new position on the board
    """
    #changes the current postion to the new jump location
    position = end_location
    return position


def math_commands(instruc, score):
    """
    This function will split up the instruction and alter the score based on it
    :param instruc: This needs to be the instruction that was landed on
    :param score: This needs to be the current score
    :return: Returns the updated score
    """
    #spliting by space to interpret the actual integer in the message
    math = instruc.split(" ")
    if math[0] == "add":
        score += int(math[1])
    elif math[0] == "sub":
        score -= int(math[1])
    elif math[0] == "mul":
        score *= int(math[1])
    return score


def user_parameters(user_input):
    """
    This function is to make the input interpretable by checking if there is a space and split it if there is
    if not, that means the user didnt give a seed and the generate_random_map function handle creating one
    :param user_input: This needs to be the initial user input that gives the length and seed
    :return: Returns the length of the board and seed of the board if applicable
    """
    #whether there is a space or not in the input will tell if there is a seed
    if " " in user_input:
        map_data = user_input.split(" ")
        length = int(map_data[0])
        the_seed = int(map_data[1])
    else:
        length = int(user_input)
        the_seed = None
    return length, the_seed
 

def play_game(game_map):
    """
    This is the game function that will run everything and where all of the other functions will be called from
    :param game_map: This needs to be the user's input of board length and seed
    """
    #to create and display the grid
    length, the_seed = user_parameters(user_input)
    map_list = generate_random_map(length, the_seed)
    the_display_grid = make_grid(len(map_list))
    for i in range(len(map_list)):
        fill_grid_square(the_display_grid, len(map_list), i, (str(i)+"\n"+str(map_list[i])))
    for i in range(len(the_display_grid)):
        print(''.join(the_display_grid[i]))

    score = 0
    pos = 0
    dice_result = roll_dice()
    pos += dice_result
    instruc = map_list[pos]
    print("Pos: "+str(pos)+" Score: "+str(score)+", "+"Instruction: "+instruc+ " Rolled: "+str(dice_result))

    #to continue looping until the game ends at "hlt"
    while instruc != "hlt":
        if "add" or "sub" or "mul" in instruc:
            score = math_commands(instruc, score)
        dice_result = roll_dice()
        test_pos = pos + dice_result
        if test_pos > len(map_list):
            new_pos = int(test_pos) % len(map_list)
            pos = int(new_pos)
        elif test_pos == len(map_list):
            pos = int(0)
        else:
            pos += dice_result

        if "jmp" in instruc:
            jmp_location = instruc.split(" ")
            end_location = jmp_location[1]
            end_loc = jmp_command(end_location)
            pos = int(end_loc)
        instruc = map_list[pos]
        print("Pos: "+str(pos)+" Score: "+str(score)+", "+"Instruction: "+instruc+ " Rolled: "+str(dice_result))
    print("Final Pos: "+str(pos)+" Final Score: "+str(score)+", Instruction hlt")


if __name__ == '__main__':
    #taking the user input here to pass it as an argument into my play_game function
    user_input = input('Board Size and Seed: ')
    play_game(user_input)
    pass
