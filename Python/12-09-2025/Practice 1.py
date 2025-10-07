'''
num=int(input("Enter a number: \n"))
if num>0:
    print("The number is positive")
elif num<0:
    print("The number is negative")
else:
    print("0")


num=int(input("Enter a number: "))
if num % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")

num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
op=input("Enter the operator(+,-,*,/): ")
if op=="+":
    print("Reuslt: ", num1+num2)
elif op=="-":
    print("Result: ", num1-num2)
elif op=="*":
    print("Result: ", num1*num2)
elif op=="/":
    if num2 !=0:
        print("Result: ", num1/num2)
    else:
        print("Error")
else:
    print("Invalid")

age=int(input("Enter your age: "))
if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible")
'''
marks=int(input("Enter your marks: "))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else: 
    print("Fail")