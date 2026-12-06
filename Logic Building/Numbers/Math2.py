class m:
    def __init__(self):
        self.num = int(input("Enter number: "))

    def evenOdd(self):
        if self.num % 2 == 0:
            print("Even number.")
        else:
            print("Odd number.")

    def positiveNegative(self):
        if self.num > 0:
            print("Entered number is POSITIVE.")
        elif self.num < 0:
            print("Entered number is NEGATIVE.")
        else:
            print("Entered nuber is ZERO.")

    def largestOfTwo(self):
        a = self.num 
        b = int(input("Enter second number."))

        if a > b:
            print(f"{a}:A is Greater Than B:{b}")
        elif a < b:
            print(f"{a}:A is Less than B:{b}")
        else:
            print("Entere numbers are ZERO")

    def largestOfThree(self):
        a = self.num
        b = int(input("Entered 2nd number."))
        c = int(input("Entered 3rd nuber."))
        li = [a, b, c]
        largeNum = 0
        for i in range(len(li)):
            if li[i] > largeNum:
                largeNum = li[i]
        print(f"Large number of Three. :{largeNum} ")
            
            

    def primeNumber(self):
        a = self.num
        if a < 1:
            print("Negative number cant be prime number.")
        for i in range(2, a):
            if self.num % i == 0:
                print("Entered number is not primeNumber.")
                break
        else:
            print("Entered number is primeNumber.")


    def leepYear(self):
        year = self.num
        if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
            print("Entered Year is Leep Year.")
        else:
            print("Entered year is not Leep Year.")

    def armstrongNumber(self):
        # An Armstrong number (also called a narcissistic number) is an integer that equals 
        # the sum of its own digits, each raised to the power of the total number of digits.
        temp = num = self.num
        digit = 0
        total = 0
        count = len(str(num))
        while temp > 0:
            digit = temp % 10
            total += digit ** count
            temp //= 10

        if self.num == total:
            print("Entered number is the Armstrong number.")
        else:
            print("Entered nuuumber is not Armstrong number.")


    def palindrom(self):
        temp = num = self.num
        rev = 0
        digit = 0
        while temp > 0:
            digit = temp % 10
            rev = rev * 10 + digit
            temp //= 10

        if num == rev:
            print("Entered number is the PALINDROM.") 
        else:
            print("Entered number is not PALINDROM.")

    def reverseNumber(self):
        num = self.num
        temp = num
        digit = 0
        rev = 0
        while temp > 0:
            digit = temp % 10
            rev = rev * 10 + digit
            temp //= 10

        print("reverseNumber is: ", rev)
            

    def countDigits(self):
        num = self.num
        count = 0
        temp = num
        while temp > 0:
            count += 1
            temp //= 10


        print("Count is: ", count)



    def sumOfDigit(self):
        a = self.num
        digit = 0
        temp = a
        total = 0
        while temp > 0:
            digit = temp % 10
            total += digit
            temp //= 10

        print("Sum of digits is: ",total)
        

    def factorial(self):
        num = self.num
        fact = 1

        for i in range(2, num+1):
            fact *= i

        print(f"factorial is: {fact}")


    def fabonacci(self):
        num = self.num
        a = 0
        b = 1

        for i in range(1, num + 1):
            print(a, end=" ")
            c = a + b
            a = b
            b = c


    def GCDorHCF(self):
        a = self.num
        b = int(input("Entere second number."))

        while b != 0:
            a, b = b, a % b

        print("GCD or HCF is:", a)

    def HCf2(self):
        a = self.num
        b = int(input("Entere second number."))

        while b != 0:
            c = a % b
            a = b
            b = c

        print("GCD is:", a)


    def lcm(self):
        a = self.num
        v = int(input("Entere second number."))

        x = a
        y = v

        while y != 0:
            x, y = y, x % y

        lcm = (a * v) // x

        print("LCM is:", lcm)


    def perfectNumber(self):
        num = self.num
        total = 0
        for i in range(1, num):
            if self.num % i == 0:
                total += i

        if total == num:
            print("Entered number is perfectNumber.")
        else:
            print("NOt perfect number.")


    def strongNumber(self):
        temp = num = self.num
        total = 0
        digit = 0
        while temp != 0:
            digit = temp % 10

            fact = 1
            for i in range(1, digit+1):
                fact *=i

            total += fact
            temp //= 10


        if num == total:
            print("Entered number is strongNumber.")
        else:
            print("Not Strong number...!")


m1 = m()
m1.strongNumber()
