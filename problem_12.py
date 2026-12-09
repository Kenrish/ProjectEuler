# Project Euler Question 12

def tri_num( num ):                  #Creating triangular number of nth iteration
    tri = ( num * (num + 1 ) ) // 2
    return tri

def div_count( given_num ):     #number of divisors in nth iteration
    divisors = 0
    i = 1
    while i * i <= given_num:
        if given_num % i == 0:
            divisors += 1
            if i != given_num//i:
                divisors += 1
        i += 1
    return divisors

def ask():

    try:
        ip = int(input("Enter the number of divisors required: "))
    except:
        ip = None

    if ip == None:
        return 500
    return ip

def main():
    divisors = 0
    iteration = 1
    check = True
    Ask = ask()
    while divisors <= Ask:
        total = tri_num( iteration )
        divisors = div_count( total )
        if divisors <= Ask:
            iteration += 1
            print(total)
    print( f"Ans: {total}" )

if __name__ == "__main__":
    main()
