student = {
    "Name": "Rahul",
    "Age": 20,
    "Course": "BSc CS",
    "City": "Mumbai",
    "Marks": 85
}

print("Original Dictionary:", student)

# 1. Access
print("Name:", student["Name"])

# 2. Add
student["Grade"] = "A"
print("After Adding:", student)

# 3. Update
student["Age"] = 21
print("After Updating:", student)

# 4. Remove
student.pop("City")
print("After Removing:", student)

# 5. Display Keys
print("Keys:", student.keys())