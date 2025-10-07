'''
total=0
for num in range(1,51):
    total+=num
print("Sum of the numbers is: ", total)

num=int(input("Enter the number: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num*i}")

num = int(input("Enter the number: "))
factorial=1
i=1
while i<=num:
    factorial*=i
    i+=1
print(f"Factorial of {num} is:", factorial)

for i in range(1,5):
    print('*'*i)
'''
num = int(input("Enter a number to check if it is prime or not: "))
if num <= 1:
    print(num, "is not a prime number.")
else:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            print(num, "is not a prime number.")
            break
    else:
        print(num, "is a prime number.")
