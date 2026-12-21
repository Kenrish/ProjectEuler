# Problem 15 ProjectEuler
# Okay so the problem can be solved using permutations.
# The answer to the given question will be 40C20

from math import comb

def com(a=40, b=20):
    return comb(a, b)

def main():
    try:
        a = int(input("Enter the number of moves possible: "))
    except:
        a = None

    try:
        b = int(input("Enter the number of right-side move possible: "))
    except:
        b = None

    if a == None and b == None:
        ans = com()
    elif a == None:
        ans = com(b = b)
    elif b == None:
        ans = com(a)
    else:
        ans = com(a,b)

    print( f"The answeer to the question is: {ans}" )

if __name__ == "__main__":
    main()
