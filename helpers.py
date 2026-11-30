import random
import time


def generate_unique_email() -> str:
    timestamp = int(time.time())
    random_num = random.randint(100, 999)
    return f"test_student_{timestamp}_{random_num}@yandex.ru"

def generate_unique_ad_title(base_title: str = "Тестовый товар") -> str:
    random_num = random.randint(1000, 9999)
    return f"{base_title} #{random_num}"