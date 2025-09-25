"""
def checkLogin(username, password):
    user= {"ayo" : "1234" , "dayo": "abcd"}
    if username in user and user[username] == password:
        return {"status" : "success", "message" : f"Welcome {username}!"}
    return {"status" :  "error", "message" : "Invalid username or password"}
print(checkLogin("ayo" , "1234"))
"""
"""
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade : B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")
"""
"""
age= int(input("Enter your age: "))

if age >= 18:
    if age < 21:
        print("You can enter but cannot drink alcohol.") 
    else:
        print("You can enter and drink alcohol.")
else:
        print("You cannot enter")

x = 7
if x > 5 and x < 10:
    print("x is beteween 5 and 10")

if x < 5 or x < 10:
    print("x is either less than 5 or greater than 10")

if not ( x == 7):
    print("x is  not 7")
"""
#fist work
score= int(input("Enter your  score: "))
def get_grade (score) :
    if score >= 90:
        return ("A")
    elif score >= 75:
        return("B")
    elif score >= 60:
        return("C")
    else:
        return("F")
print(get_grade(score))

#second
n= int(input("Get number: "))
def get_number(n):
    if n % 2 == 0:
        return "Even"
    else: 
        return "Odd"
print(get_number(n))


#third
a= float(input("Enter first number: "))
b= float(input("Enter second number: "))
operator= (input("Enter operator: "))
def calculator(a ,b, operator):
    if operator == "+" :
       return a + b 
    elif operator == "-" :
       return a - b 
    elif operator  == "*" :
        return a * b  
    elif operator == "/" :
        return a / b
    else :
        return "Invalid operator"
print(calculator(a, b, operator))


#forth
age= int(input("Enter your  age: "))
def can_vote(age):
    if age < 18:
        return "Not eligible"
    elif  age < 21:
       return "Young voters"
    elif age >= 21:
        return "Eligible voter" 
    else:
        return "You cannot enter"
print(can_vote(age))


#fifth
n= int(input("Input number: "))
def classify_number(n):
    if n > 0 and n % 2 == 0:
        return "Positive Even"
    elif n > 0 and n % 2 != 0:
        return "Positive Odd"
    elif n < 0 :
        return "Negative"
    else:
        return "Zero"
print(classify_number(n))



 




    