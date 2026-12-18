file = open("student.txt", "w")
file.write("Welcome to Python Internship")
file.close()

file = open("student.txt", "r")
data = file.read()

print(data)

file.close()