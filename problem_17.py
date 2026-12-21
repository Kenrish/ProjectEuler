# ProjectEuler qestion 17

ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]

tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

def word(n):        #this code is for finfing words in a single number
    if n == 1000:
        return "onethousand"
    if n >= 100:
        rest = n%100
        suffix = "and" + word(rest) if rest else ""
        return ones[n // 100] + "hundred" + suffix
    if n >= 20:
        return ones[n % 10] + tens[n // 10]
    return ones[n]

def main():
    # try:
    #     ip = int(input("Enter a number (leave blank for 1000): "))
    # except:
    #     ip = 1000
    print(sum(len(word(n)) for n in range(1, 1001)))

if __name__ == "__main__":
    main()
