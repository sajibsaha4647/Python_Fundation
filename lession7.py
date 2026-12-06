# ==============Lesson 7: Functions

# A basic function
def greeting(name):
    return f"hellow, {name}"

print(greeting("microsoft"))


# Default parameter
def  power(base,exp=2):
    return base ** exp

print(power(3), power(3,3))


# Returning more than one value

def min_max(numbers):
    return min(numbers), max(numbers)

low,high = min_max([4,5,6,7])
print(low,high)

# *args takes any number of positional values; **kwargs takes any number of keyword values

def total(*args):
    return sum(args)

print(total(1))

def showingInfo(**keywords):
    for k,v in keywords.items():
        print(k,"=", v)

showingInfo(name="sajib",language = "python")

# Lambda (a small one-line function)

square = lambda x:x*x 
print(square(5))

# map, filter and sorted with lambda
nums = [1,2,3,4,5,6]
print(list(map(lambda x:x*2, nums)))
print(list(filter(lambda x:x%2 == 0, nums)))
people = [("Ali",30),("Bob",22), ("cat",27)]
print(sorted(people ,key = lambda p:p[1]))

# Recursion (a function that calls itself)
def factorial(n):
    if n<=1:
        return 1
    return n*factorial(n-1)
print(factorial(5))   # 120

# Scope: local and global variables

counter = 0

def increment():
    global counter
    counter += 5

increment()

print("counter", counter)

# ---------- EXERCISE ----------
# 1. Write is_prime(n)
# 2. Write a calculator(a, b, op) function
# 3. Write reverse_words("hello world") -> "world hello"

def is_prime(n):
    if n<2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
        return True

# print(is_prime(20))

print([n for n in range(30) if is_prime(n)])
print(is_prime(20))


def reverse_words(text):
    return " ".join(text.split())[::-1]
print(reverse_words("hello world python"))
