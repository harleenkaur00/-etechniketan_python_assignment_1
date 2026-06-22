
student_name = input("Enter Student Name: ")
age = int(input("Enter Age: "))
city = input("Enter City: ")
course_name = input("Enter Course Name: ")

marks_sub1 = float(input("Enter Marks in Subject 1: "))
marks_sub2 = float(input("Enter Marks in Subject 2: "))
marks_sub3 = float(input("Enter Marks in Subject 3: "))

total_marks = marks_sub1 + marks_sub2 + marks_sub3
percentage = (total_marks / 300) * 100

print("\n--- Student Details ---")
print(f"Name: {student_name}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Course: {course_name}")
print(f"Total Percentage: {percentage:.2f}%")
