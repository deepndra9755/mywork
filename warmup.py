
# College student grade calculation
# Calculate individual grades, averages, class average,
# class topper, lowest scorer and highest individual marks.

class Student:
    number_of_student: int = 4

    def __init__(self, roll: int, marks: list[int]):
        self.roll = roll
        self.marks = marks

    def grade_calculation(self):
        total_marks = sum(self.marks)
        average = total_marks / len(self.marks)

        if total_marks >= 450:
            grade = "A+"
        elif total_marks >= 400:
            grade = "A"
        elif total_marks >= 350:
            grade = "B"
        elif total_marks >= 300:
            grade = "C"
        elif total_marks >= 250:
            grade = "D"
        else:
            grade = "F"

        return average, grade


# Creating student objects
studentOut = Student(1, [33, 34, 32, 45, 32])
studentOut1 = Student(2, [33, 44, 77, 94, 90])
studentOut2 = Student(3, [54, 34, 67, 45, 32])
studentOut3 = Student(4, [80, 70, 92, 85, 89])

students = [studentOut, studentOut1, studentOut2, studentOut3]


# Individual student results
for student in students:
    average, grade = student.grade_calculation()
    print(f"Roll: {student.roll}, Average: {average:.2f}, Grade: {grade}")


# Class average
class_avg = sum(s.grade_calculation()[0] for s in students) / len(students)

# Class topper and lowest scorer based on total marks
class_topper = max(students, key=lambda s: sum(s.marks))
class_low_scorer = min(students, key=lambda s: sum(s.marks))

# Student with highest individual subject marks
highest_marks_student = max(students, key=lambda s: max(s.marks))

print("\n------ CLASS STATISTICS ------")
print(f"Class Average: {class_avg:.2f}")
print(f"Class Topper: Roll {class_topper.roll}, Total: {sum(class_topper.marks)}")
print(f"Class Lowest Scorer: Roll {class_low_scorer.roll}, Total: {sum(class_low_scorer.marks)}")
print(f"Highest Individual Marks: Roll {highest_marks_student.roll}, Marks: {max(highest_marks_student.marks)}")
