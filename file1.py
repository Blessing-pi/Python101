#Opening file

f = open("mytext.txt", "r")
print(f.read())
f.close()

with open ("notes.txt", "r") as f:
    print(f.read())

with open("python.py", "w") as f:
    f.write("hello world\n")

with open("python.py", "a") as f:
    f.write("Another line \n ")
