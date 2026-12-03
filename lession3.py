# Lesson 3: Strings 

s = "Hellow, python world"

print(len(s)) #length
print(s[0],s[-1]) 
print(s[0:5])

# Common methods
print(s.upper())
print(s.lower())
print(s.replace("World", "Learner"))
print(s.split(", ")) 
print(s.find("python")) 
print(s.count("o"))
print(" space ".strip())
print(s.startswith("Hellow"),s.endswith("!"))
print("_".join(["a","b","c"]))


# f-strings (the best way to format text)
name, score = "Nano",76.987
print(f"{name} score {score:.2f}")
print(f"{'left':<10} | {'right':>10}|") #take space from left < and take space from right > big area take space

text = """line1
line2
"""
print(text)

# ---------- EXERCISE ----------
# 1. Check whether a word is a palindrome (e.g. "madam")
# 2. Count the vowels in a sentence

word = "madam"

# Character:  m  a  d  a  m  s
# Index:      0  1  2  3  4  5
# Negative:  -6 -5 -4 -3 -2 -1


print(word[::-2]) #string[start:end:step]

print(word, "palindrome?", word == word[::-1])


sentence = "Python is awesome"
vouwel = 0

for ch in sentence.lower():
    if ch in "aeiou":
        vouwel +=1 
print("vouwel:",vouwel)