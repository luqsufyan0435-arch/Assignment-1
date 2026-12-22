
# Task 1: Multiplication Table

def multiplication_table():
    num = int(input("Enter a number: "))
    for i in range(1, 11):
        print(f"{num} * {i} = {num * i}")

multiplication_table()


# Task 2: Check Prime Number

def check_prime():
    num = int(input("Enter a number: "))
    if num < 2:
        print("Not Prime")
    else:
        is_prime = True
        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print("Prime Number")
        else:
            print("Not Prime")

check_prime()



# Task 3: Reverse String

text = input("Enter a word: ")

reversed_text = ""
for ch in text:
    reversed_text = ch + reversed_text

print("Reversed: ",reversed_text)    


# Task:4 Count the vowels and consonants in a sentance
def count_vowels_consonants(s):
        sentence = input("Eter a sentence: ").lower
        vowels = "aeiou"
        vowel_count = 0
        consonant_count = 0

        for char in s:
            if ch in vowels:
                vowel_count += 1
            elif ch.isalpha():
                consonate_count += 1

            print("vowels:",vowel_count)
            print("consonates:", consonate_count)   
 # 5 Task Even and Odd
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_sum = 0
odd_sum = 0

for i in numbers:
    if i % 2 == 0:
        print(i, "Even hai")
        even_sum = even_sum + i
    else:
        print(i, "Odd hai")
        odd_sum = odd_sum + i

print("Even numbers ka sum hai:",even_sum)
print("Odd number ka sum hai:",odd_sum)
    # Task 6: Star Pattern

n = 5
for i in range(1, n+1):
    print("*" *i)  

# Task 7

import random
secret = random.randint(1, 10)

while True:
    try:
        guess = int(input("Guess number 1 to 10: "))
    except:
        print(" Enter a Number ")
        continue
    if guess == secret:
        print("Correct")
        break
    elif guess < secret:
        print("Too low")
    else:
        print(" Too high")

    



 
# check prime number






