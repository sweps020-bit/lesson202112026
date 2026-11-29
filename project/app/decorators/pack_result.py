from functools import wraps
from typing import Any


def pack_result(function):
    @wraps(function)
    def wrapper(*args, **kwargs) -> dict[str, Any]:
        # before calculation
        result = function(*args, **kwargs)
        # after calculation
        return {'result': result, 'status': 'success'}

    return wrapper


@pack_result
def add_numbers(number1: float, number2: float) -> float:
    return number1 + number2


@pack_result
def multiply_numbers(number1: float, number2: float) -> float:
    return number1 * number2


@pack_result
def greet(name: str) -> str:
    return f'Привіт, {name}!'


@pack_result
def is_number_bigger_than_10(candidate: float) -> bool:
    return candidate > 10


if __name__ == '__main__':
    print(add_numbers(2, 3))
    print(multiply_numbers(4, 6))
    print(greet('Оля'))
    print(is_number_bigger_than_10(5))