import csv

dep = {}
students_data = []
with open(r"E:\Python Classes\Email\students.csv", "r") as myfile:
    reader = csv.DictReader(myfile)
    for row in reader:
        students_data.append(row)
def show_menu():
    while True:
        print("========== CSV DATA ANALYZER ==========")
        print("""   1. Show All Students
        2. Search Student
        3. Highest Scorer
        4. Average Marks
        5. Duplicate Records
        6. Department Count
        7. Export Report
        8. Exit""")
        func = int(input("Enter the No. of the function that you want to perform from the MENU: "))
        if func == 1:
            show_all_stud(students_data)
        elif func == 2:
            search(students_data)
        elif func == 3:
            topper_name, max_marks = topper(students_data)
            print(f"Topper: {topper_name}")
            print(f"Maximum Marks: {max_marks}")
        elif func == 4:
            avg, counter = average(students_data)
            print(f"Average Marks of Students: {avg}")
        elif func == 5:
            dup = duplicate(students_data)
            print(f"Duplicate found: {dup}")
        elif func == 6:
            dep = department(students_data)
            print(f"Departments: {dep}")
        elif func == 7:
            report()
        elif func == 8:
            break
        else:
            print("Enter the index from the menu")
def show_all_stud(data):
    for row in data:
        print(row)
def search(data):
    found = 0
    user_input = input("Enter Student Name to search for: ")
    for row in data:
        if row.get("Name") == user_input:
            print(row)
            found += 1
    if found == 0:
        print("Student Not Found")
def topper(data):
    max_marks = 0
    for row in data:
        if int(row.get("Marks")) >= max_marks:
            max_marks = int(row.get("Marks"))
            topper = row.get("Name")
    return topper, max_marks
def average(data):
    counter = 0
    total = 0
    for row in data:
        total += int(row.get("Marks"))
        counter += 1
    avg = total/counter
    return avg, counter
def duplicate(data):
    dup = []
    dupli = set()
    for row in data:
        if str(row) in dupli:
            dup.append(str(row))
        else:
            dupli.add(str(row))
    return dup
def department(data):
    dep = {}
    for row in data:
        dep[row.get("Department")] = dep.get(row.get("Department"), 0)+1
    return dep
def report():
    topper_name, max_marks = topper(students_data)
    avg, counter = average(students_data)
    dup = duplicate(students_data)
    dep = department(students_data)
    with open("Report.txt","w") as myfile2:
        myfile2.write(f"""CSV DATA ANALYZER REPORT

Total Students : {counter}

Average Marks : {avg}

Topper : {topper_name}
Marks : {max_marks}

Departments

{dep}

Duplicate Records

{dup}""")
show_menu()