# =============Lesson 2: Operators

a,b = 17,5

print("Add:", a+b)
print("sub:", a-b)
print("mul:", a*b)
print("Div:",a/b)
print("floor div: ", a//b) #(drops the decimal part)
print("Mod:", a%b)
print("Power:", a**2)

# Comparison operators give True or False

print(a> b, a<b, a==b,a !=b, a>=b, a>=40, b<=4)

# Logical operators
print(True and False) #false
print(True or false) #true
print(not True) #false

# Assignment shortcuts

n = 10
n +=10 # n= n+10
n -= 2
n *= 3

n //=2  # just remove after . value like 5.67 //= ? ans 5 

print("n = ", n)

# Membership and identity

print("a" in "apple") #true
print(3 not in [1,2,3]) # false
x = None

print(x is None) # true

# ---------- EXERCISE ----------
# 1. Convert 100 Celsius to Fahrenheit (F = C * 9/5 + 32)
# 2. Check whether a number is even using %

c = 100

print("Fahrenheit", c*9/5+32)
num = 32
print(num, "is even?", num % 2 == 0)