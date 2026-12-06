print("""
AOC 2026 Day 5, Part 1 and 2
Title: Rhythmic Factory
Subject: All possible nums from microwave buttons.
""")

from time import time
from math import comb, perm

with open("AOC_2026_5_input.txt") as f:
    buttons = f.read().rstrip().split(' ')

#part1
def do_button_sequence(buttons):
    value = 0
    for b in buttons:
        old_val = value
        if b == '[oct]':
            value = int(oct(value)[2:])
        elif b == '[bksp]':
            value = value//10
        elif b[1:-1].isnumeric():
            value = 10*value + int(b[1])
        elif b[1] == '*':
            value*=int(b[2:-1])
        elif b[1] == '/':
            value = value//int(b[2:-1])
        elif b.count('>') != 0:
            nums = b.split('->')
            value = int(str(value).replace(nums[0][1:], nums[1][0:-1]))
        else:
            print("Unexpectected Key:", b)
        if value > 9999:
            value = old_val
    return value

start_time = time()
button_indexes = '012345678'
possible_nums = {}
for button1 in button_indexes:
    one_button = [buttons[int(button1)]]
    possible_nums[do_button_sequence(one_button)] = 1
    for button2 in button_indexes:#.replace(button1, ''):
        two_buttons = [buttons[int(button1)], buttons[int(button2)]]
        possible_nums[do_button_sequence(two_buttons)] = 1
        for button3 in button_indexes:#.replace(button1, '').replace(button2, ''):
            three_buttons = [buttons[int(button1)], buttons[int(button2)], buttons[int(button3)]]
            possible_nums[do_button_sequence(three_buttons)] = 1

possible = sum(possible_nums.keys())
print("Sum of all possible numbers given three presses: {0}. {1:.3f} seconds.".format(possible, time()-start_time))

#part2, inspiration from Dave Eddy from You Suck At Programming

def do_one_button(value, button):
    old_val = value
    if button == '[oct]':
        value = int(oct(value)[2:])
    elif button == '[bksp]':
        value = value//10
    elif button[1:-1].isnumeric():
        value = 10*value + int(button[1])
    elif button[1] == '*':
        value*=int(button[2:-1])
    elif button[1] == '/':
        value = value//int(button[2:-1])
    elif button.count('>') != 0:
        nums = button.split('->')
        value = int(str(value).replace(nums[0][1:], nums[1][0:-1]))
    else:
        print("Unexpectected Key:", b)
    if value > 9999:
        value = old_val
    return value

start_time = time()
possible_nums = {}
to_try = [0]
while len(to_try) > 0:
    value = to_try.pop()
    for b in buttons:
        result = do_one_button(value, b)
        if (result != value) and (list(possible_nums.keys()).count(result) == 0):
            possible_nums[result] = None
            to_try.append(result)

possible = sum(possible_nums.keys())
print("Sum of all possible numbers given all the presses: {0}. {1:.3f} seconds.".format(possible, time()-start_time))

print("\nFinished in 20463 place")
