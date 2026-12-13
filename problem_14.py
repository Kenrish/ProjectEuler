# collatz sequence 

def chain_len( n, cache={1: 1} ):
    path = list()

    while n not in cache:
        path.append(n)
        n = 3 * n + 1 if n%2 else n // 2

    length = cache[n]
    for value in reversed(path):
        length += 1
        cache[value] = length
    return length

def main():
    best = max( range( 1, 1000000 ), key = chain_len )
    print(f"Answer: {best} ({chain_len(best)} terms)")

if __name__ == "__main__":
    main()
