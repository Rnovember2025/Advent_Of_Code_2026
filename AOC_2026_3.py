print("""
AOC 2026 Day 3, Parts 1 and 2.
Title: Foggy Forest
Subject: Finding squares (including rotations)
""")

from time import time

with open("AOC_2026_3_input.txt") as f:
    lines = [l.rstrip() for l in f]

#part1
start_time = time()
tree_locations = []
for l in lines:
    location_row = []
    for i in range(len(l)):
        if l[i] == '#':
            location_row.append(i)
    tree_locations.append(location_row[:])

def find_common(l1, l2): #relies on lists with unique entries
    common = 0
    for i in l1:
        if l2.count(i):
            common += 1
    return common

def gap_form(l, side_length):
    gaps = []
    for i in range(len(l)):
        for j in range(i+1,len(l)):
            new_gap = (l[i], l[j]-l[i])
            if new_gap[1] == side_length:
                gaps.append(new_gap)

    return gaps[:]

def num_squares(l1, l2, side_length):
    return find_common(gap_form(l1, side_length), gap_form(l2, side_length))

squares = 0
while len(tree_locations):
    next_row = tree_locations.pop()
    
    for i in range(len(tree_locations) - 1, -1, -1):
        side_length = len(tree_locations) - i
        row = tree_locations[i]
        
        squares += num_squares(next_row, row, side_length)

print("Squares Found: {0}, in {1:.3f} seconds".format(squares, time()-start_time))

#part2
def get_at_slant(row, col, row_dist, col_dist):
    step1 = row+row_dist
    step2 = col+col_dist

    if ((step1 >= 0) and (step1 < len(lines))) and ((step2 >= 0) and (step2 < len(lines[0]))):
        return lines[step1][step2]
    return '.'

def check_for_square(row, col, row_dist, col_dist):
    for i in range(3):
        if get_at_slant(row, col, row_dist, col_dist) == '#':
            row += row_dist
            col += col_dist
            row_dist, col_dist = col_dist, -row_dist
        else:
            return 0
    return 1

start_time = time()
squares = 0
for row in range(len(lines)):
    for column in range(len(lines[0])):
        if lines[row][column] == '#':
            for i in range(row,row+column+1):
                for j in range(column+1, len(lines[0])):
                    if check_for_square(row, column, i-row, j-column):
                        squares += 1

print("Rotated Squares Found: {0}, in {1:.3f} seconds".format(squares, time()-start_time))

print("\nFinished in 15494 place")
