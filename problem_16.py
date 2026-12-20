# ProjectEuler problem 16

def __ans__( num, power ):
    eqt = pow( num, power )
    _sum_ = 0
    while eqt > 0:
        last = eqt % 10
        _sum_ += last
        eqt //= 10
    return _sum_

def main():
    num = int(input( "Enter the base: " ))
    power = int(input( "Enter the power: " ))
    ans = __ans__( num, power )

    print( f"The answer is: {ans}" )


if __name__ == "__main__":
    main()
