#having multiple varaiables inside one variable

my_dict= {}

student = {
    "name": "John",
    "age": 16,
    "courses": ["Math", "English"]
}
print(student["name"])
print(student.get("age"))
print(student.get("courses"))

#changing numbers
student["age"] = 19
print(student)

#adding a new key and value
student["phone number"] = "08067484923245"
print(student)
student.pop("courses")
print(student)

student.pop.item()
print(student)