from colorama import *
from math import ceil

#Manually entered
my_places = {1:1500, 2:1844,3:15494, 4:3651, 5:20463, 6:1978}

#This program relies on this text being up to date.
#If it's been a while, copy this text from the Stats
#portion of the AOC website, starting at "Each * ..."
text = """Each * or * represents up to 2814 users.

12       0      0  
11       0      0  
10       0      0  
 9       0      0  
 8       0      0  
 7       0      0  
 6   11401   6232  ********
 5   24683   2828  ***********
 4   32554   1866  *************
 3   45157  13030  **********************
 2   72478   9458  ******************************
 1  102437   4492  ***************************************"""




lines = [l.rstrip() for l in text.splitlines()]
firstline = lines[0].split('*')
firstline = firstline[0] + Style.BRIGHT + '\x1b[38;5;184m' + '*' + Fore.WHITE + Style.NORMAL + firstline[-1]
print(firstline)
print("The " + Style.BRIGHT + '\x1b[38;5;40m' + '*' + Fore.WHITE + Style.NORMAL + " is my placement.")
print(Style.BRIGHT, end='')

star_val = int(lines[0].split(' ')[7])

for l in lines[2:]:
    data_bits = dict.fromkeys(l.split(' '))
    del data_bits['']
    data_bits = list(data_bits)

    if len(data_bits) == 2:
        print(l)
    elif len(data_bits) == 4:
        num_gold_stars = ceil(int(data_bits[1])/star_val)
        num_silv_stars = len(data_bits[-1]) - num_gold_stars
        my_place = ceil(my_places[int(data_bits[0])]//star_val)
        star_string_gold = '\x1b[38;5;184m' + '*'*my_place + '\x1b[38;5;40m' + '*' + '\x1b[38;5;184m' + '*'*(num_gold_stars - my_place - 1)
        star_string_silv = '\x1b[38;5;60m' + '*'*num_silv_stars
        new_line = l[0:-1*len(data_bits[-1])] + star_string_gold+star_string_silv+Fore.WHITE
        print(new_line) 
    else:
        print("Unexpected Line")
