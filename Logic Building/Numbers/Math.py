class Math:
    
    def __init__(self):
        self.num = int(input("Enter a Number: "))


    def evenOrOdd(self):
        if self.num == 0:
            print("Entered number is an Zero...!")
        elif self.num == 1:
            print("Entered number is an One....!")
        elif self.num % 2 == 0:
            print("Entered number is an even number...!")
        else:
            print("Entered number is an Odd number...!")

    def positiveNegitive(self):
        if self.num > 0:
            print("Entered number is positive...!")
        elif self.num < 0:
            print("Entered number is Negitive..!")
        else:
            print("Enter number is Zero...!")


    def largeOfTwo(self):
        while True:
            print("\n Select Your Choice...!")
            print("1. 2 Digit of largest Number..!")
            print("2. 3 Digit of largest Number..!")
            choice = int(input("Enter Your Choice: "))

            if choice == 1:
                a = self.num
                b = int(input("Enter 2nd number: "))

                if a > b:
                    print(f"\n A is Greater than B {a} > {b}")
                    break
                elif a < b:
                    print(f"\n A is Less than B {a} < {b}") 
                    break
                else:
                    print("All number is equal.")
                    break
                    
            elif choice == 2:
                a = self.num
                b = int(input("Enter 2nd number: "))
                c = int(input("Enter 3rd number: "))
                
                if a > b and a > c:
                    print(f"A is Greater Than B and C {a} > {b} & {c}")
                    break
                elif b > a and b > c:
                    print(f"B is Greater than A and C {b} > {a} & {c}")
                    break
                elif c > a and c > b:
                    print(f"C is Greater than A and B {c} > {a} & {b}")
                    break
                else:
                    print(f"All numbers are is equal...!")
                    break


    def primeNum(self):
        if self.num <= 1:
            print("Entered number is not prime_number....!")
        else:
            for i in range(2, self.num):
                if self.num % i == 0:
                    print("Entered number is not prime number...!")
                    break
            else:
                print(f"Entered number is the prime number: {self.num}")

    def leepYear(self):
        if (self.num % 4 == 0 and self.num % 100 != 0) or self.num % 400 == 0:
            print("Entered year is Leep Year.")
        else:
            print("Entered year is the Not Leep Year")
            
    def armstrongNumber(self):
        temp = num1 = self.num
        total = 0
        count = 0
        while temp > 0:
            count += 1
            temp  //= 10

        print("Count: ", count)

        for i in range(count):
            digit = num1 % 10
            total += digit ** count
            num1 //= 10

        print("Total is: ", total)
        if self.num == total:
            print("armstrongNumber.")
        else:
            print("Not armstrongNumber.")

    def palindromeNumber(self):
        original = self.num
        reverse_num = 0
        while self.num > 0:
            digit = self.num % 10
            reverse_num = reverse_num * 10 + digit
            self.num //= 10

        if original == reverse_num:
            print("Entered number are palindromeNumber.")
        else:
            print("Entered number are not palindromeNumber.")

    def reverse_num(self):
        original_number = self.num
        reverse_number = 0

        while self.num > 0:
            digit = self.num % 10
            reverse_number = reverse_number * 10 + digit
            self.num //= 10

        print("reverse_number: ", reverse_number)

    def countDigit(self):
        temp = self.num
        count = 0
        while temp > 0:
            count += 1
            temp //= 10
        print("Given number have total Digits are: ", count)

    def sumOFDigits(self):
        temp = self.num
        sum = 0
        while temp > 0:
            Digit = temp % 10
            sum += Digit
            temp //= 10
        print("sum is: ", sum)

    def factorial(self):
        temp = self.num
        fact = 1

        if self.num < 0:
            print("Factorial is not defined for negative numbers...!")
        else:
            while temp > 0:
                fact *= temp
                temp -= 1

            print("Factorial is: ", fact)

    def fabonacci_seris(self):
        num = self.num
        a = 0
        b = 1

        for i in range(num):
            print(a, end=" ")

            c = a + b
            a = b
            b = c

    def GCDorHCF(self):
        a =  self.num
        b = int(input("Enter the 2nd number: "))

        while b != 0 :
            rem = a % b
            a = b
            b = rem

        print( "GCD/HCF",a, end=" ")



    def LCF(self):

        a = a1 = self.num
        b = b2 = int(input("Enter the 2nd number: "))

        while b != 0:
            rem = a % b
            a = b
            b = rem
        
        gcd = a
        lcm = (a1 * b2 ) // gcd
        print("Least Comman Factor is: ", lcm)


    def power(self):
        a = self.num
        b = int(input("Entered power number: "))

        temp = a
        result = 0
        while temp != 0:
            result = a ** b
            temp -= 1

        print(f"{b} Power of {a} = Result: {result}")

    
    def perfect_number(self):
        total = 0
        
        for i in range (1, self.num):
            if self.num % i == 0:
                total += i

        if total == self.num:
            print("Entered number is perfect number: ", self.num)
        else:
            print("Not perfect number.")



    def strongNumber(self):
        total = 0
        digit = 0
        a = self.num
        while a > 0:
            digit = a % 10
            fact = 1
            for i in range(1, digit + 1):
                fact *= i
            total += fact
            a //= 10


        if total == self.num and self.num >= 0:
            print("Strong number.")
        else:
            print("Not Strong number.")

m1 = Math()
m1.strongNumber()
