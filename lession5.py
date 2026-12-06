# ======Lesson 5: Loops

# for loop with range(start, stop, step)

for i in range(1,6):
    print(i, end=" ") # 1 2 3 4 5

for i in range(10, 0, -2): #this will minus 10-2 = 8 starts with
    print(i, end=" ")

# Looping over a string or a list
for ch in "\nabs":
    print(ch) 

fruits = ["apple","banana", "mango"]
# for index ,fruits in enumerate(fruits):
#     print(index,fruits)

for fruit in fruits:
    print(fruit)

# while loop
count = 0
while count < 3:
    print("count = ",count)
    count += 1
# break and continue

for n in range(10):
    if n== 3:
        continue
    if n==7:
        break
    print(n , end=" ")

# Nested loop: multiplication table
for i in range(1,4):
    for j in range(1,4):
        print(f"{i}x{j}={i*j}", end="\t")

# ---------- EXERCISE ----------
# 1. Sum of the numbers 1 to 100
# 2. Print a star pyramid with 5 rows
# 3. Check whether a number is prime
# 4. Print the first 10 Fibonacci numbers

total = 0
for i in range(1,101):
    total +=i
    print("sum:", total)

for i in range(1,6):
    print(i)
    print(" "*(5-i) + "*" * (2 * i-1))

num = 29

isPrime = num > 1

for i in range(2,int(num**0.5)+1):
    if num % i == 0:
        isPrime = False
        break
    print(num, "is prime ?", isPrime)


# fibonacci
a, b = 0, 1
for _ in range(10):
    print(a, end=" ")
    temp = a      # Save the old value of 'a'
    a = b         # Now it is safe to overwrite 'a'
    b = temp + b  # Use the saved old 'a'

    # temp = 0
    # a = 1
    # b = 0+1

    # temp = 1
    # a = 1
    # b = 1+1

    # temp = 1
    # a = 2
    # b = 1+2

    # temp = 2
    # a = 3
    # b = 2+3
