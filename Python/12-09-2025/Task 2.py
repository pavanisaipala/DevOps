even_numbers = []
odd_numbers = []

for i in range(10):
    num = int(input(f"Enter number {i + 1}: "))
    
    if num < 0:
        continue  # Skip negative numbers
    
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

sum_even = sum(even_numbers)
sum_odd = sum(odd_numbers)

print("\nEven numbers:", even_numbers)
print("Odd numbers:", odd_numbers)
print("Sum of even numbers:", sum_even)
print("Sum of odd numbers:", sum_odd)
