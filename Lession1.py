# ======Lesson 1: Variables and data types

name = "nanosoft"
age = 35
height = 5.6
isEnable = True
nothing = None
print(name)

print(name, age, height, isEnable, nothing)

print(type(name))

# Assign several variables at once
x,y,z  = 1,2,3

a=b = c = 0


print(x, y, z, a, b, c)

# Swap two values

x, y=y,x

print("After swap:", x, y)

# Type conversion

num_str = "100"
num = int(num_str)
print(num+50)
print(str(age)+"years")
print(float('3.15'))
print(bool(0),bool(1),bool(""),bool("hi"))

# Constants are written in UPPERCASE (a naming convention only)

PI = 3.1416

# ---------- EXERCISE ----------
# Make variables for your name, city and birth year.
# Print: "My name is ___, I live in ___ and I am ___ years old."

# ---------- SOLUTION ----------

my_name = "sajib"
city = "Dhaka"
birth_year = 2000
current_year = 2016
print(f"My name is {my_name}, i live in {city} and i am {current_year-birth_year} years old")