
from utilities import numbers, strings

num = int(input("Enter a number: "))
text = input("Enter a string: ")


print(f"Is {num} a prime number? {numbers.is_prime(num)}")
print(f"Factorial of {num} is {numbers.factorial(num)}")


print(f"Reversed string: {strings.reverse(text)}")
print(f"Is '{text}' a palindrome? {strings.is_palindrome(text)}")
