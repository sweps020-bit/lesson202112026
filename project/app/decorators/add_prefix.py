from functools import wraps


def add_prefix(prefix: str):
    def wrapper_1(function):
        @wraps(function)
        def wrapper(*args, **kwargs) -> str:
            # before calculation
            result = function(*args, **kwargs)
            # after calculation
            return f'{prefix} {result}'

        return wrapper

    return wrapper_1


@add_prefix('[INFO]')
def get_message() -> str:
    return 'Application started'


@add_prefix('[ERROR]')
def get_error(code: int) -> str:
    return f'Something went wrong, code {code}'


@add_prefix('[WARNING]')
def get_warning(name: str) -> str:
    return f'Disk {name} is almost full'


if __name__ == '__main__':
    print(get_message())
    print(get_error(404))
    print(get_warning('C'))