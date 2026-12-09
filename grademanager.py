def get_grade(mark):
    if mark >= 90:
        return 'A'
    elif mark >= 80:
        return 'B'
    elif mark >= 70:
        return 'C'
    elif mark >= 60:
        return 'D'
    else:
        return 'E'


students = []


def add_student():
    name = input("Enter student name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        return

    try:
        mark = float(input("Enter student mark (0-100): "))
        if mark < 0 or mark > 100:
            print("Mark must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid input. Please enter a numeric value for the mark.")
        return

    grade = get_grade(mark)
    student = {'name': name, 'mark': mark, 'grade': grade}
    students.append(student)
    print("Student added successfully.")


def show_students():
    if not students:
        print("No students to display.")
        return

    print("\nStudent List:")
    marks = []
    for student in students:
        print(f"Name: {student['name']:<20} Mark: {student['mark']:<5} Grade: {student['grade']}")
        marks.append(student['mark'])

    average_mark = sum(marks) / len(marks)
    print(f"\nAverage Mark: {average_mark:.2f}")
    print(f"Highest Mark: {max(marks)}")
    print(f"Lowest Mark: {min(marks)}")


while True:
    print("\n====student grade manager====")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Exit")
    choice = input("Enter your choice (1-3): ")
    if choice == '1':
        add_student()
    elif choice == '2':
        show_students()
    elif choice == '3':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 3.")

