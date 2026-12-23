num_students = int(input("Enter the number of students: "))

if num_students < 0:
    print("Invalid input! Number of students cannot be negative.")

elif num_students == 0:
    print("No students found.")

else:
    total = 0
    highest = -1
    highest_name = ""
    lowest = 101
    lowest_name = ""
    passed_count = 0
    failed_count = 0
    a_plus_count = 0
    result_table = ""

    for i in range(1, num_students + 1):
        print(f"\n--- Student {i} ---")
        name = input("Enter student name: ")
        marks = int(input(f"Enter marks for {name} (0-100): "))

        while marks < 0 or marks > 100:
            print("Invalid marks! Please enter a number between 0 and 100.")
            marks = int(input(f"Enter marks for {name} (0-100): "))

        if marks >= 80:
            grade = "A+"
            gpa = 5.00
            passed_count += 1
            a_plus_count += 1
        elif marks >= 70:
            grade = "A"
            gpa = 4.00
            passed_count += 1
        elif marks >= 60:
            grade = "A-"
            gpa = 3.50
            passed_count += 1
        elif marks >= 50:
            grade = "B"
            gpa = 3.00
            passed_count += 1
        elif marks >= 40:
            grade = "C"
            gpa = 2.00
            passed_count += 1
        elif marks >= 33:
            grade = "D"
            gpa = 1.00
            passed_count += 1
        else:
            grade = "F"
            gpa = 0.00
            failed_count += 1

        total += marks

        if marks > highest:
            highest = marks
            highest_name = name

        if marks < lowest:
            lowest = marks
            lowest_name = name

        row = f"{name:<10} {marks:<8} {grade:<8} {gpa:.2f}"
        print(f"Result -> Name: {name} | Marks: {marks} | Grade: {grade} | GPA: {gpa:.2f}")
        result_table += row + "\n"

    average = total / num_students

    print("\n======================================")
    print("         SCHOOL RESULT SHEET          ")
    print("======================================")
    print(f"{'Name':<10} {'Marks':<8} {'Grade':<8} {'GPA'}")
    print("--------------------------------------")
    print(result_table, end="")
    print("======================================")

    print("\n--- Class Summary ---")
    print(f"Class Average : {average:.2f}")
    print(f"Highest Marks : {highest_name} ({highest})")
    print(f"Lowest Marks  : {lowest_name} ({lowest})")
    print(f"Passed        : {passed_count}")
    print(f"Failed        : {failed_count}")
    print(f"Total A+      : {a_plus_count}")
