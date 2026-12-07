
# Python Collections

# List
subjects = ["Python", "AI", "Machine Learning"]
subjects.append("Data Science")
print("List:", subjects)

# Tuple
marks = (85, 90, 95)
print("Tuple:", marks)

# Set (removes duplicates)
numbers = {10, 20, 20, 30, 40}
print("Set:", numbers)

# Dictionary
student = {
    "name": "Mounika",
    "age": 21,
    "cgpa": 9.38
}
print("Dictionary:", student)
print("Student name:", student["name"])

# Loop through dictionary
for key, value in student.items():
    print(key, ":", value)
