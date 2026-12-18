name = input("Enter student name: ")

sub1 = int(input("Enter marks of subject 1: "))
sub2 = int(input("Enter marks of subject 2: "))
sub3 = int(input("Enter marks of subject 3: "))

total = sub1 + sub2 + sub3
percentage = total / 3

print("Student Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage)

if percentage >= 35:
    print("Result: Pass")
else:
    print("Result: Fail")