import string

def count_vowels(text: str) -> int:
    vowels = set("aeiouаеёиоуыэюя")
    return sum(1 for ch in text.lower() if ch in vowels)

def find_common_elements(list1: list, list2: list) -> list:
    result = []
    for item in list1:
        if item in list2 and item not in result:
            result.append(item)
    return result

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def is_pangram(text: str) -> bool:
    en_alphabet = set(string.ascii_lowercase)
    ru_alphabet = set("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")
    letters = set(text.lower())
    return en_alphabet.issubset(letters) or ru_alphabet.issubset(letters)

def group_by_length(words: list[str]) -> dict[int, list[str]]:
    groups: dict[int, list[str]] = {}
    for word in words:
        groups.setdefault(len(word), []).append(word)
    return groups

def compress_string(string: str) -> str:
    if not string:
        return string

    parts = []
    current_char = string[0]
    count = 1

    for ch in string[1:]:
        if ch == current_char:
            count += 1
        else:
            parts.append(f"{current_char}{count}")
            current_char = ch
            count = 1
    parts.append(f"{current_char}{count}")

    compressed = "".join(parts)
    return compressed if len(compressed) < len(string) else string

def is_strong_password(password: str) -> bool:
    if len(password) < 8:
        return False
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_special = any(ch in string.punctuation for ch in password)
    return has_upper and has_lower and has_digit and has_special

def flatten_list(nested_list: list) -> list:
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result

def word_frequency(text: str) -> dict[str, int]:
    frequencies: dict[str, int] = {}
    for raw_word in text.split():
        word = raw_word.strip(string.punctuation).lower()
        if word:
            frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies

def divide_elements(numbers: list, divisor: float) -> list[float]:
    if divisor == 0:
        raise ValueError("Делитель не может быть равен нулю")
    return [num / divisor for num in numbers]
