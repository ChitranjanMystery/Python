'''
>
# Program to print student(s) with the second lowest grade
if __name__ == '__main__':
    students = []

    # Read the number of students
    n = int(input("Enter number of students: "))

    # Collect names and scores
    for _ in range(n):
        name = input("Enter student name: ")
        score = float(input("Enter student score: "))
        students.append([name, score])

    # Extract all scores and find the second lowest
    scores = [student[1] for student in students]
    unique_scores = sorted(set(scores))  # Remove duplicates
    second_lowest = unique_scores[1]

    # Get names with second lowest score
    result = [student[0] for student in students if student[1] == second_lowest]

    # Print sorted names
    print("\nStudents with the second lowest score:")
    for name in sorted(result):
        print(name)
'''




'''
>
# Program to find the average score of a student from a record

if __name__ == '__main__':
    # Read number of students
    n = int(input("Enter number of students: "))

    # Dictionary to store student names and their scores
    student_marks = {}

    # Input student names and scores
    for _ in range(n):
        name, *line = input("Enter name and 3 scores separated by space: ").split()
        scores = list(map(float, line))
        student_marks[name] = scores

    # Input the name of the student to query
    query_name = input("Enter student name to calculate average: ")

    # Check and calculate average if student exists
    if query_name in student_marks:
        scores = student_marks[query_name]
        average = sum(scores) / len(scores)
        print(f"{average:.2f}")
    else:
        print("Student not found.")
'''



# Palindrome Triangle
for i in range(1, int(input("Enter the num: ")) + 1): print(((10 ** i - 1) // 9) ** 2)
