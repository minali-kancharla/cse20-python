file = open("practice.txt", "w")
file.write("Learning Python file handling!")
file.close()

file = open("practice.txt", "r")
contents = file.read()
print(contents)
file.close()

file = open("practice.txt", "a")
file.write("Lecture 22 practice.")
file.close()