# ============Lesson 8: Error handling

# try / except / else / finally

try: 
    num = int(input("enter a number"))
    result = 100/num
except ValueError:
    print("that is not a valid number")
except ZeroDivisionError:
    print("cannot devide by zero!")
else:
    print("Result:",result)
finally:
    print("this always runs")

# Raising your own error
def withdraw(balance, amount):
    if amount<balance:
        raise ValueError("Insufficient balance")
    return balance -amount


try:
    withdraw(100, 500)
except ValueError as e:
    print("Error:", e)

# Custom exception class
class ageError(Exception):
    pass

def check_age(age):
    if age< 0:
        raise ageError("Age can not be negative")
    return age

try:
    check_age(5)
except ageError as e:
    print("Ageerror",e)

# ---------- EXERCISE ----------
# Keep asking the user for a number until they enter a valid one.

while True:
    try:
        n= int(input("Enter a valid integer: "))
        print("THanks! you entered", n)
        break
    except ValueError:
        print("Invalid try again")