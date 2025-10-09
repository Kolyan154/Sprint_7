import random
import string

def generate_random_username(length: int = 10) -> str:
    """Генератор случайного имени пользователя"""
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))

def generate_random_password(length: int = 12) -> str:
    """Генератор случайного пароля"""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def generate_random_firstname(length: int = 8) -> str:
    """Генератор случайного имени"""
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))