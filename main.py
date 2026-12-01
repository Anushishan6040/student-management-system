students = [
    {"id": "S001", "name": "Anushka", "course": "IT"},
    {"id": "S002", "name": "Kasun", "course": "Business"},
    {"id": "S003", "name": "Nimal", "course": "Computing"}
]

print("STUDENT MANAGEMENT SYSTEM")
print("-------------------------")

for student in students:
    print(student["id"], student["name"], student["course"])