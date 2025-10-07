

def is_prime(n):
    """Check if n is a prime number"""
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def factorial(n):
    """Return factorial of n"""
    if n < 0:
        return None
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
