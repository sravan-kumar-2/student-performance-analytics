
from collections import namedtuple, defaultdict, Counter, deque, OrderedDict

# 1. Define Student data structure
Student = namedtuple(
    "Student",
    ["name", "age", "department", "marks"]
)

# 2. Create student dataset
students = [
    Student("Sravan", 20, "CSE", 92),
    Student("Rahul", 20, "CSE", 85),
    Student("Priya", 20, "ECE", 95),
    Student("Arjun", 21, "CSE", 72),
    Student("Sneha", 20, "ECE", 88),
    Student("Kiran", 21, "IT", 76),
    Student("Shiva", 20, "IT", 92),
    Student("Ram", 21, "CSE", 65)
]


# 3. Student Analytics Function
def student_analytics(students):

    print("=" * 45)
    print("       STUDENT PERFORMANCE ANALYTICS")
    print("=" * 45)

    # STAGE 1: Display Student Records
    print("\n1. STUDENT RECORDS")

    for student in students:
        print(
            f"Name: {student.name}, "
            f"Age: {student.age}, "
            f"Department: {student.department}, "
            f"Marks: {student.marks}"
        )

    print(f"\nTotal Students: {len(students)}")

    # STAGE 2: Group Students by Department
    print("\n2. DEPARTMENT-WISE STUDENTS")

    department_students = defaultdict(list)

    for student in students:
        department_students[student.department].append(student.name)

    for department, names in department_students.items():
        print(f"\n{department}: {len(names)} students")

        for name in names:
            print(name)

    # STAGE 3: Marks Frequency Analysis
    print("\n3. MARKS FREQUENCY ANALYSIS")

    marks = [student.marks for student in students]

    mark_frequency = Counter(marks)

    print("Marks:", marks)
    print("Frequency:", mark_frequency)
    print("Top 2 Frequent Marks:", mark_frequency.most_common(2))

    above_80 = sum(1 for mark in marks if mark > 80)
    exactly_92 = mark_frequency[92]

    print("Students scoring above 80:", above_80)
    print("Students scoring exactly 92:", exactly_92)

    # STAGE 4: Topper, Lowest and Average
    print("\n4. PERFORMANCE ANALYSIS")

    topper = max(students, key=lambda student: student.marks)
    lowest = min(students, key=lambda student: student.marks)

    print(f"Topper: {topper.name} - {topper.marks}")
    print(f"Lowest: {lowest.name} - {lowest.marks}")

    total_marks = sum(student.marks for student in students)
    class_average = total_marks / len(students)

    print(f"Class Average: {class_average:.2f}")

    print("\nStudents Above Class Average:")

    above_average = [
        student for student in students
        if student.marks > class_average
    ]

    for student in above_average:
        print(f"{student.name}: {student.marks}")

    # Department-wise Average
    print("\nDepartment-wise Average:")

    department_records = defaultdict(list)

    for student in students:
        department_records[student.department].append(student)

    for department, records in department_records.items():

        total = sum(student.marks for student in records)
        department_average = total / len(records)

        print(f"{department}: {department_average:.2f}")

    # STAGE 5: Recent Student Activity using deque
    print("\n5. RECENT STUDENT ACTIVITY")

    recent_students = deque(maxlen=4)

    recent_activity = [
        "Sravan",
        "Rahul",
        "Priya",
        "Arjun",
        "Sneha"
    ]

    for name in recent_activity:
        recent_students.append(name)

    print("Recent Activity:", recent_students)

    recent_students.appendleft("Kiran")

    print("After appendleft:", recent_students)

    removed_student = recent_students.popleft()

    print("Removed Student:", removed_student)
    print("Final Activity:", recent_students)

    # STAGE 6: Recently Accessed Students using OrderedDict
    print("\n6. RECENTLY ACCESSED STUDENTS")

    accessed_students = OrderedDict()

    viewed = [
        "Sravan",
        "Rahul",
        "Priya",
        "Arjun",
        "Sneha",
        "Sravan",
        "Kiran"
    ]

    for name in viewed:

        if name in accessed_students:
            accessed_students.move_to_end(name)

        else:
            accessed_students[name] = True

        # Maintain only the four most recently accessed students
        if len(accessed_students) > 4:
            accessed_students.popitem(last=False)

    print("Recent Access History:", list(accessed_students.keys()))

    print("\n" + "=" * 45)
    print("         ANALYTICS COMPLETED")
    print("=" * 45)


# 4. Call the function
student_analytics(students)
