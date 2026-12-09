print("""
AOC 2026 Day 8, Part 1 and 2
Title: Word Pass
Subject: Find letters at index 100000000000000 of sequence.
""")

from time import time

with open("AOC_2026_8_input.txt") as f:
    lines = [l.rstrip() for l in f]

seed = lines[0].split(' ')[1]
start = int(lines[1].split(': ')[1])
length = int(lines[2].split(': ')[1])

for i in range(100):
    snip = list(seed[i:(i*2)+1])
    snip.reverse()
    rsnip = ''.join(snip)

    seed += rsnip
answer = seed[start-1:start+length-1]
print(f"The Part 1 password is '{answer}'\n")


#part2
seed = lines[0].split(' ')[1]
seed_size = len(seed)
start = int(lines[1].split(': ')[1])
length = int(lines[2].split(': ')[1])

the_const = 100000000000000

def get_origin(seed_size, position):
    inc = 0
    while position > seed_size:
        inc += 1
        position -= inc
    return seed_size - position + inc

answer = ''
start_time = time()
for i in range(length):
    origin = get_origin(seed_size, the_const + start + i)
    while origin > seed_size:
        print('.',end='')
        origin = get_origin(seed_size, origin)
    print(seed[origin-1])
    answer += seed[origin-1]

print("The Part 2 password is '{0}'. {1:.3f} seconds".format(answer, time()-start_time))
    
print("\nFinished in 12565 place")
