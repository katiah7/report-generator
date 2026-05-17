name = str(input("Enter the student name: "))
backend = int(input("Enter the Backend marks: "))
frontend = int(input("Enter the Frontend marks: "))
design = int(input("Enter the Design marks: "))

def get_average (backend, frontend, design):
    average = (backend + frontend + design )/ 3
    return average

average = get_average(backend, frontend, design)

def get_grade (average):
    if average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "E"
    return(grade)

grade= get_grade(average)

def create_report(name, backend, frontend, design, average, grade):
    report = {"name": name, "backend": backend, "frontend": frontend, "design": design, "average": int(average), "grade": grade}
    return report

report=create_report(name, backend, frontend, design, average, grade)

print(report)