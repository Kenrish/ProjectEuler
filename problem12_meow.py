# First, find all the Triangle numbers
# Then, List out all the factors
# Count the factors

import time

current = 1
tri = 0
max_div = 0

found = False

while not found:
    tri += current

    n = 1
    div = 0
    while n <= tri:
        if tri % n == 0:
            div += 1 

        # print(div)
        if div > 500:
            print(tri, div)
            found = True
            break

        n += 1

    if div > max_div:
        max_div = div
        print(div)
    current += 1
    # time.sleep(1)
