# ===============Lesson 6: Lists, tuples, sets and dictionaries

nums = [5,2,8,5]
# nums.append(7) #added to end
# nums.insert(0,10)
# nums.remove(2)
last = nums.pop()
print(nums[1:3])
print(nums, last)
print(len(nums))
print(max(nums))
print(min(nums))
print(sum(nums))
# List comprehension (a short way to build a list)
squares = [x**2 for x in range (1,6)]
evens = [x for x in range(20) if x % 2 == 0]

print(squares,evens)


# ===== TUPLE: ordered and cannot be changed =====
point = (3,4)
x,y = point

print(x,y, point.count(4))

# ===== SET: unique items, no order =====

s1 = {1, 2, 3, 3}
s2 = {3, 4, 5}
# s1.add(10)

print(s1 | s2) #{1, 2, 3, 4, 5, 10}
print(s1 & s2) #{3}
print(s1 - s2) #{1, 2} its works like which one uncommon in s2(s1 poperty if have common on s2 then this was remove and uncommon are cames in)


# ===== DICTIONARY: key -> value pairs =====
student = {"name": "Imran","age": 30,"skills":["python", "Go"]}

print(student["name"])
print(student.get("email","no email"))
student["age"] = 26
student["city"]="dhaka"
# del student["skills"]

for key, value in student.items():
    print(key, "->", value)

# Dictionary comprehension
sq_dict = {n:n*n for n in range (1,6)}
print(sq_dict) 

# ---------- EXERCISE ----------
# 1. Remove duplicates from [1, 2, 2, 3, 4, 4, 5]
# 2. Count how many times each word appears in a sentence
# 3. Find the second largest number in a list
duplicates = [1, 2, 2, 3, 4, 4, 5]
duplicates2 = ["sajib","sajib"]

solveDuplicate = (list(set(duplicates)))
solveDuplicate = (list(set(duplicates2)))
print(solveDuplicate)


sentence = "the cat and the dog and the bird"

freq = {}

for word in sentence.split():
   if word in freq:
    freq[word] = freq[word] + 1
    print("step one", freq[word])
   else:
    freq[word] = 1
    print("step step 2", freq[word])

print(freq)

data = [10,45,32,45,8]

unique_sorted = sorted(set(data), reverse=True)
print(unique_sorted)