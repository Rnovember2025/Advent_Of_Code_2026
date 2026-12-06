print("""
AOC 2026 Day 2, Parts 1 and 2.
Title: Fulminating Farmland
Subject: Longest distance through string
""")


with open("AOC_2026_2_input.txt") as f:
    program = f.read()[0:-1]

#part1
def find_next(current, next_waypoint):
    cpos = 'roygbv'.find(current)
    npos = 'roygbv'.find(next_waypoint)

    if cpos < npos:     return npos-cpos
    else:               return (6-cpos)+npos

all_way = 'r'+program
distance = 0
for i in range(len(program)):
    distance += find_next(*all_way[i:i+2])

print("Distance traveled: ", distance)


#part 2
program = ''.join([l*program.count(l) for l in 'rvbgyo'])
all_way = 'r'+program
distance = 0
for i in range(len(program)):
    distance += find_next(*all_way[i:i+2])

print("Distance traveled (reordered program): ", distance)

print("\nFinished in 1844 place")
