import re
from random import randint

def dieCount(txt):
    return re.search("^[0-9]+", txt).group()

def dieFaces(txt):
    return re.search("d[0-9]+", txt).group()[1:]

def modParity(txt):
    try:
        parity = re.search("[+-]", txt).group()
    except:
        parity = None
    return parity

def modValue(txt):
    try:
        mod = re.search("[+-][0-9]+", txt).group()[1:]
    except:
        mod = None
    return mod

def roll(txt):
    count = dieCount(txt)
    faces = dieFaces(txt)
    parity = modParity(txt)
    modifier = modValue(txt)

    res = 0
    for i in range(int(count)):
        res += randint(1,int(faces))
    if parity == "+":
        res += int(modifier)
    elif parity == "-":
        res -= int(modifier)
    return res 

def main():
    # Have user input a string formatted (a/d)(num)d(num)(+/-)(num)(+/-)(...)
    doLoop = True
    while doLoop:
        dice = input("What would you like to roll? (x to stop)\n")
        if dice.lower() == 'x':
            doLoop = False
            continue
        else:
            res = roll(dice)
        print(f"You rolled a {res}")

main()
