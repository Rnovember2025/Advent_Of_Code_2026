print("""
AOC 2026 Day 1, Parts 1 and 2.
Title: Dusty Shed
Subject: Common IDs
""")
    

with open("AOC_2026_1_input.txt") as f:
    lines = f.readlines()

ids = [int(l[0:-1]) for l in lines]

id_count = dict.fromkeys(ids)

amounts = [(ids.count(k), k) for k in id_count.keys()]

amounts.sort()

print("Product of most common: ", amounts[-1][1]*amounts[-2][1]*amounts[-3][1])

print("Product of least common: ", amounts[0][1]*amounts[1][1]*amounts[2][1])

print("\nFinished approximately in 1500 place")
