# Lesson 9: File handling and modules

import math
import random
from datetime import datetime
import json

# Modules from the standard library

print(math.sqrt(16))
print(math.pi)
print(math.ceil(4.3))
print(math.floor(4.8))

print(random.randint(1,10))

print(random.choice(["a","b","c"]))

print(datetime.now().strftime("%y-%m-%d %H:%M:%S"))

date_text = "26-12-06 15:19:30"

# Converts text into a real datetime object
dt_object = datetime.strptime(date_text, "%y-%m-%d %H:%M:%S")
print(dt_object)

# Writing a file ("w" overwrites, "a" appends)

with open("notes.txt","w") as f:
    f.write("line 1\n")
    f.write("line 2\n")

with open("notes.txt","a") as f:
    f.write("line 3 (appended) \n")


# Reading a file

with open("notes.txt", "r") as f:
    content = f.read()
print(content)

with open("notes.txt") as f:
    for line in f:
        print("->", line.strip())

# JSON: save and load data

data = {"name":"new name", "skills":["python","Go"]}

with open("data.json","w") as f:
    json.dump(data,f,indent=2)


with open("data.json") as f:
    loaded = json.load(f)

print(loaded["skills"])


# ---------- EXERCISE ----------
# Count the lines and words in notes.txt


with open("notes.txt") as f:
    lines = f.readlines()

words = sum(len(line.split()) for line in lines)
print(f"Lines: {len(lines)}, Words: {words}")


