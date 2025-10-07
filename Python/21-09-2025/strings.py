

def reverse(text):
    """Return reversed string"""
    return text[::-1]

def is_palindrome(text):
    """Check if string is a palindrome"""
    cleaned = ''.join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]
