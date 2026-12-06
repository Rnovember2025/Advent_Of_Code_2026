print("""
AOC 2026 Day 4, Part 1 and 2
Title: Perilous Pier
Subject: Shortest repeating strings (with wildcards)
""")

from time import time
from math import ceil

with open("AOC_2026_4_input.txt") as f:
    lines = [l.rstrip() for l in f]

program = lines[:]
start_time = time()
total = 0
for l in program:
    length = len(l)
    if (length - l.count('?')) < 2:
        total += 1
        continue
    
    for i in range(1,len(l)+1):
        snip = list(l[0:i])
        failed = 0
        for shift in range(1,ceil(length/i)):
            snip_to_compare = l[shift*i:shift*i + i].ljust(i,'?')
            for place in range(i):
                char1 = snip[place]
                char2 = snip_to_compare[place]
                if char1 == '?' and char2 != '?':
                    snip[place] = char2
                elif char1 != '?' and char2 == '?':
                    pass
                elif char1 == char2:
                    pass
                else:
                    failed = 1
                    break
            if failed:
                break
        if not failed:
            total += i
            #print(''.join(snip))
            break
print("Requires {0} instructions. Completed in {1:.3f} seconds".format(total, time()-start_time))


# part 2 is pretty ridiculous. I created a seperate test file, with
# 12254000 characters, with a shortest repeating pattern of 12254
# instructions, and this code found it in 3.3 seconds.
l = ''.join(lines)
start_time = time()
total = 0
length = len(l)
for i in range(1,len(l)+1):
    snip = list(l[0:i])
    failed = 0
    for shift in range(1,ceil(length/i)):
        snip_to_compare = l[shift*i:shift*i + i].ljust(i,'?')
        for place in range(i):
            char1 = snip[place]
            char2 = snip_to_compare[place]
            if char1 == '?' and char2 != '?':
                snip[place] = char2
            elif char1 != '?' and char2 == '?':
                pass
            elif char1 == char2:
                pass
            else:
                failed = 1
                break
        if failed:
            break
    if not failed:
        total += i
        break;
print("Requires {0} instructions. Completed in {1:.3f} seconds".format(total, time()-start_time))

print("\nFinished in 3651 place")
