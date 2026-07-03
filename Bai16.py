def check(number):
    x = str(number)
    y = x[::-1]
    if x==y:
        print(f'Number {number} is palindrome number')
    else:
        print(f'Number {number} is not palindrome number')

check(125)
check(121)
