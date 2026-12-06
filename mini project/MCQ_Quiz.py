questions = {
    "1. Which keyword is used to define a function in Python?" : "def",
    "2. What is the output of print(10 // 3)" : "3.33",
    "3. Which data type stores True or False values?" : "bool",
    "4. What is the output of len('Python')?" : "6",
    "5. Which loop is commonly used to iterate over a sequence in Python?" : "for loop"
}

score = 0

for question in questions:
    print("\nQuestion: ",question)
    ans = input("Enter Ans: ")
    if ans == questions[question]:
        print("\nAnswer is Correct..!")
        score += 1
    
    else:
        print("\nAns is incorrecr")

print(f"Score is {score} `/` 5")
