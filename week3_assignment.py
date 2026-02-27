# Python Programming Bootcamp - Week 3 Assignment
# Topics: Sets, Tuples, Lists, Dictionaries

# --------------------
# Set Questions
# --------------------

# 1
fruits = {"Apple", "Banana", "Mango", "Orange", "Grapes"}
fruits.add("Pineapple")
fruits.remove("Banana")
print("Final Set:", fruits)

# 2
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print("Union:", set1.union(set2))
print("Intersection:", set1.intersection(set2))

# --------------------
# Tuple Questions
# --------------------

# 3
numbers = (10, 20, 30, 40, 50)
print("First:", numbers[0])
print("Last:", numbers[-1])

# 4
t = (10, 20, 30, 40, 50)
print("Sum:", sum(t))

# 5 (Tuples are immutable - this will cause an error if uncommented)
# t = (1, 2, 3)
# t[1] = 5

# --------------------
# List Questions
# --------------------

# 6
cities = ["Lahore", "Karachi", "Islamabad", "Peshawar", "Quetta"]
cities.append("Multan")
cities.insert(1, "Swat")
print("Updated Cities:", cities)

# 7
nums = [2, 4, 6, 8, 10]
for i in range(len(nums)):
    nums[i] = nums[i] * 2
print("Doubled List:", nums)

# --------------------
# Dictionary Questions
# --------------------

# 8
marks = {"Math": 85, "English": 78, "Science": 90}
print("Math Marks:", marks["Math"])

# 9
marks["English"] = 88
marks["Computer"] = 92
print("Updated Dictionary:", marks)

# 10
for subject, mark in marks.items():
    print(subject + ":", mark)

# --------------------
# Mini Project - Student Result Manager
# --------------------

student_marks = {}

student_marks["Math"] = int(input("Enter Math marks: "))
student_marks["English"] = int(input("Enter English marks: "))
student_marks["Science"] = int(input("Enter Science marks: "))

total = sum(student_marks.values())
average = total / len(student_marks)

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("Total:", total)
print("Average:", average)
print("Grade:", grade)
