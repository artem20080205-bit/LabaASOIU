from functools import wraps


def print_result(function):
    """Печатает имя и результат вызова, сохраняя возвращаемое значение."""

    @wraps(function)
    def wrapper(*args, **kwargs):
        result = function(*args, **kwargs)
        print(function.__name__)
        if isinstance(result, list):
            for item in result:
                print(item)
        elif isinstance(result, dict):
            for key, value in result.items():
                print(f"{key} = {value}")
        else:
            print(result)
        return result

    return wrapper


if __name__ == "__main__":
    @print_result
    def example(value):
        return value

    for value in (1, "iu5", {"a": 1, "b": 2}, [1, 2]):
        example(value)
