print("""
AOC 2026 Day 6, Part 1 and 2
Title: Obscured Airfield
Subject: Untangling Lights. (Puzzle solve algorithm)
""")

from time import time

with open("AOC_2026_6_input.txt") as f:
    lines = [l.rstrip() for l in f]

#part 1

start_time = time()
temp = [l.split('-') for l in lines]
structures = {}
for i in temp:
    structures[int(i[0])] = [int(a) for a in i[1].split(',')]

#create an entry for every existing light

for lights in list(structures.values()):
    for l in lights:
        structures.setdefault(l, [])

corner_center = 0
for center in structures.keys():
    for s in structures.items():
        if s[1].count(center):
            if not structures[center].count(s[0]):
                structures[center].append(s[0])
    if len(structures[center]) == 2:
        corner_center = center

grid = [[0 for i in range(41)] for i in range(41)]
grid[0][0] = corner_center
grid[1][0] = structures[corner_center][0]
grid[0][1] = structures[corner_center][1]

edges = {}
for s in structures.items():
    if len(s[1]) != 4:
        edges[s[0]] = s[1][:]

placed = [corner_center, *structures[corner_center]]

for row in range(2,41):
    possibles = edges[grid[row-1][0]]
    for p in possibles:
        if placed.count(p):
            continue
        if len(structures[p]) == 4:
            continue
        grid[row][0] = p
        placed.append(p)
        
for col in range(2,41):
    possibles = edges[grid[0][col-1]]
    for p in possibles:
        if placed.count(p):
            continue
        if len(structures[p]) == 4:
            continue
        grid[0][col] = p
        placed.append(p)

def common(l1, l2):
    c = []
    if len(l1) > len(l2):
        for l in l1:
            if l2.count(l):
                c.append(l)
    else:
        for l in l2:
            if l1.count(l):
                c.append(l)
    return c

for row in range(1,41):
    for col in range(1,41):
        c = common(structures[grid[row][col-1]], structures[grid[row-1][col]])
        c.remove(grid[row-1][col-1])
        grid[row][col] = c[0]

print("ID of center light: {0}. {1:.3f} seconds.".format(grid[20][20], time()-start_time))

for i in range(41):
    for j in range(41):
        if grid[i][j] == 1:
            startcoord1 = (i,j)
        if grid[i][j] == 2:
            startcoord2 = (i,j)
        if grid[i][j] == 3:
            startcoord3 = (i,j)
        if grid[i][j] == 2026:
            pi = [[i],[j]]
            
def print_grid():
    for i in range(41):
        print(grid[i])


#part 2, Found in Excel by importing the resulting grid [obtained through print_grid()], and flipping it.
print("Position of ID 2026: 33,50. Found with Excel.")
        
print("\nFinished in 1978 place")
