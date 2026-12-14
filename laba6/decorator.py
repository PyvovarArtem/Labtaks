from functools import wraps


def reverse_words(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if not isinstance(result, str):
            return result
        words = result.split()
        return " ".join(reversed(words))
    return wrapper