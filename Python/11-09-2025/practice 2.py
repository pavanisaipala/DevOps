#1
language="Python"
print(language)
#2
x,y,z="100","200","300"
print(x,y,z)
#3
a=b=c=0
print(a+b+c)
#4
num1=int(input("Enter the number\n"))
num2=int(input("Enter the number\n"))
sum=num1+num2
diff=num1-num2
prod=num1*num2
if num2 !=0:
    quotient=num1/num2
else:
    quotient="Undefined"
print("Sum: ", sum)
print("diff: ", diff)
print("prod: ", prod)
print("quotient: ", quotient)
#5
number = int(input("\nEnter a number: "))
square = number ** 2
cube = number ** 3
print("Square of", number, "is:", square)
print("Cube of", number, "is:", cube)
#6
celsius = float(input("\nEnter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("{celsius}°C is equal to {fahrenheit}°F")
#7
string = input("Enter a string: ")
reversed_string = string[::-1]
print("Reversed string:", reversed_string)
#8
string = input("Enter a string: ")
vowels = "aeiouAEIOU"
count = sum(1 for char in string if char in vowels)
print("Number of vowels:", count)
#9
string = input("Enter a string: ")
cleaned_string = string.replace(" ", "").lower()
if cleaned_string == cleaned_string[::-1]:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
#10
numbers = [12, 7, 5, 20, 33, 8, 14, 9, 40, 21]
even_numbers = [num for num in numbers if num % 2 == 0]
print("Even numbers:", even_numbers)
#11
numbers = [12, 7, 5, 20, 33, 8, 14, 9, 40, 21]
largest = smallest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num
print("Largest number:", largest)
print("Smallest number:", smallest)
#12
list1 = [1, 2, 3, 4]
list2 = [5, 6, 7, 8]
merged_list = list1 + list2
print("Merged list:", merged_list)
#13
numbers = (10, 20, 30, 40, 50)
total = sum(numbers)
print("Sum of tuple elements:", total)
#14
numbers = (10, 20, 30, 40, 50)
element = int(input("Enter element to check: "))
if element in numbers:
    print(f"{element} exists in the tuple.")
else:
    print(f"{element} does not exist in the tuple.")
#15
numbers = (10, 20, 30)
numbers_list = list(numbers)
numbers_list.append(40)
numbers = tuple(numbers_list)
print("Updated tuple:", numbers)
#16
student_marks = {
    "Alice": 85,
    "Bob": 90,
    "Charlie": 75
}
total_marks = sum(student_marks.values())
average_marks = total_marks / len(student_marks)
print("Average marks:", average_marks)
#17
string = input("Enter a string: ")
freq_dict = {}
for char in string:
    if char in freq_dict:
        freq_dict[char] += 1
    else:
        freq_dict[char] = 1
print("Character frequency:", freq_dict)
#18
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged_dict = {**dict1, **dict2}
print("Merged dictionary:", merged_dict)