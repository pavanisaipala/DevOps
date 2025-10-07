numbers = []
positive_count = 0
negative_count = 0
zero_count = 0
for i in range(10):
    num = int(input(f"Enter number {i + 1}: "))
    numbers.append(num)
for num in numbers:
    if num > 0:
        positive_count += 1
    elif num < 0:
        negative_count += 1
    else:
        zero_count += 1
print("\nNumber of positive numbers:", positive_count)
print("Number of negative numbers:", negative_count)
print("Number of zeros:", zero_count)
