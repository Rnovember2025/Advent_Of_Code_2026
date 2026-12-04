import sys
if not ("idlelib" in sys.modules):
    color = True
    from colorama import Fore
else:
    color = False
    
for i in range(1,13):
    try:
        if color: print(Fore.GREEN, end='')
        exec(f"import AOC_2026_{i}")
        print("\n\n\n################################\n")
    except:
        if color: print(Fore.RED, end='')
        print(f"[ Day {str(i).ljust(3)}]")
