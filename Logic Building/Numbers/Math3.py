# Even odd
def evenodd():
    n = int(input("Enter number: "))
    if n % 2 == 0:
        print("Entered number is even number.")
    else:
        print("odd number.")

def positive():
    n = int(input("Entere a number: "))
    if n > 0:
        print("Entered number is greater.")
    elif n < 0:
        print("Entered number is negative.")
    else:
        print("Entered number is Zero.")

def largestOfTwo():
    n1 = int(input("Enter a number: "))
    n2 = int(input("Enter 2nd number: "))

    if n1 > n2:
        print(f"n1:{n1} is greater than n2{n2}")
    else:
        print(f"n1:{n1} is less than n2:{n2}")

# largestOfTwo()

def largestOfThree(a, b, c):
    li = list([a, b, b])
    large = 0
    for i in range(len(li)):
        if li[i] > large:
            large = li[i]

    print("Large: ", large)

# largestOfThree(19, 29, 20)
        
def primeNumber(a):
    if a < 1:
        print("Entered number is not be less than 1 or one.")
    for i in range(2, a):
        if a % i == 0:
            print("not prime number.")
            break
    else:
        print("Prime number.")

# primeNumber(7)

def leepYear(year):
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        print(f"Leap year: {year}")
    else:
        print("Not leep year.")

# leepYear(2006)

def armstrong(num):
    temp = num1 = num
    digit = 0
    total = 0
    count = len(str(num1))
    while temp != 0:
        digit = temp % 10
        total += digit ** count
        temp //= 10

    if total == num:
        print("Armstrong number.")
    else:
        print("Not Armstrong number.")

# armstrong(153)

def palindrom(num):
    temp = num
    rev = 0
    digit = 0
    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp //= 10

    if rev == num:
        print("Number is Palindrom")
    else:
        print("Not Palindrom.")

# palindrom(111) 

def reverse(num):
    temp = num
    digit = 0
    rev = 0
    while temp > 0:
        digit = temp % 10
        rev = rev *10 + digit
        temp //= 10

    print("reverse number: ",rev) 

# reverse(1234)

def count(num):
    temp = num
    count = 0

    while temp != 0:
        count += 1

        temp //= 10

    print("Count is:", count)

# count(7507691722)

def sumOfDigit(num):
    digit = 0
    temp = num
    total = 0
    while temp > 0:
        digit = temp % 10
        total += digit
        temp //= 10

    print("Total: ",total)

# sumOfDigit(9356781722)

def factorial(num):
    fact = 1
    temp = num

    for i in range(1, temp+1):
        fact *= i

    print("factorial: ", fact)

# factorial(5)

def fabonacci(num):
    a = 0
    b = 1
    temp = num
    for i  in range(1, temp + 1):
        c = a + b
        print(a, end=" ")
        a = b
        b = c

# fabonacci(10)

def gcd(num1, num2):
    a = abs(num1)
    b = abs(num2)

    while b != 0:
        a, b = b, a % b

    print("GCD:",a)

# gcd(12, 18)

def lcm(num1, num2):
    a = abs(num1)
    b = abs(num2)

    while b != 0:
        a, b = b, a % b

    lcm = (num1 * num2) // a
    print("LCM:",lcm)

# lcm(12, 18)

def power(base, pow):
    a = abs(base)
    b = abs(pow)
    result = 1
    while b != 0:
        result = result * a
        b -= 1

    print("Power:",result)

# power(2, 3)

def perfectNumber(num):
    total = 0
    if num < 0:
        print("Enter positive number.")

    for i in range(1, num):
        if num % i == 0:
            total += i

    if total == num:
        print("perfect number")
    else:
        print("NOt perfect number.")

# perfectNumber(6)

def strongNumber(num):
    temp = num
    digit = 0
    total = 0
    while temp != 0:
        digit = temp % 10

        fact = 1

        for i in range(1, digit+1):
            fact *= i

        total +=fact
        temp //= 10

    if total == num:
        print("Strong Number.")
    else:
        print("Not perfect number.")

# strongNumber(145)
