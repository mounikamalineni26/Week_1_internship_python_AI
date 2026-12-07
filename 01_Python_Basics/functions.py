
# Python Functions

def calculate_average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)


def check_result(average):
    if average >= 75:
        return "Distinction"
    elif average >= 50:
        return "Pass"
    else:
        return "Fail"


student_marks = [85, 90, 78, 92, 88]

average = calculate_average(student_marks)
result = check_result(average)

print("Marks:", student_marks)
print("Average:", average)
print("Result:", result)
