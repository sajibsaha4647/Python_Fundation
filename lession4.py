# Lesson 4: Input and conditions


age = int(input("Enter your age: "))
# input() always returns text (str), so convert it when you need a number

if age < 13:
    print("Child")
elif age < 20:
    print("Teenager")
elif age < 60:
    print("Adult")
else:
    print("Senior")

# Nested if with a logical operator
has_ticket = True
if age>= 18 and has_ticket:
    print("you can enter")

# Ternary (one-line if/else)
status = "Adult" if age>=18 else "Minor"
print(status)

# match-case (Python 3.10 and newer)
day = input("Enter day number (1-3):")

match day:
    case "1":
        print("Monday")
    case "2":
        print("Tuesday")
    case "3":
        print("wednesday")
    case _:
        print("Unknown")


# ---------- EXERCISE ----------
# Take a marks input (0-100) and print the grade:
# 80+ A+, 70+ A, 60+ B, 50+ C, 40+ D, otherwise F

# ---------- SOLUTION ----------
marks = int(input("Enter marks: "))
if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 80:
    print("A+")
elif marks >= 70:
    print("A")
elif marks >= 60:
    print("B")
elif marks >= 50:
    print("C")
elif marks >= 40:
    print("D")
else:
    print("F")