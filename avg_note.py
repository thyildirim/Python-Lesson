students = [
    {"name": "Ali", "grades": [80, 90, 70]},
    {"name": "Ayşe", "grades": [100, 90, 95]},
    {"name": "Mehmet", "grades": [60, 70, 80]}
]

def calculate_avg(students):
    
    for student in students:
        name = student.get("name")
        grades = student.get("grades")
        total = 0
        avg = 0
        for i in grades:
            total = i + total 
        avg = total / len(grades)  
        print(f"{name}: {avg}")


calculate_avg(students)

'''

def calculate_avg(students):
    for student in students:
        name = student.get("name")
        grades = student.get("grades")
        total = 0

        for grade in grades:
            total += grade

        avg = total / len(grades)
        print(f"{name}: {avg}")

calculate_avg(students)

'''