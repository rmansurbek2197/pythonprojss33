def validate_data(type):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for arg in args:
                if not isinstance(arg, type):
                    raise TypeError(f"Argument must be of type {type.__name__}")
            for key, value in kwargs.items():
                if not isinstance(value, type):
                    raise TypeError(f"Argument {key} must be of type {type.__name__}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@validate_data(int)
def add(a, b):
    return a + b

@validate_data(str)
def concat(a, b):
    return a + b

print(add(2, 3))
print(concat("Hello", "World")) 

def validate_number(func):
    def wrapper(*args, **kwargs):
        for arg in args:
            if not isinstance(arg, (int, float)):
                raise TypeError(f"Argument must be a number")
        for key, value in kwargs.items():
            if not isinstance(value, (int, float)):
                raise TypeError(f"Argument {key} must be a number")
        return func(*args, **kwargs)
    return wrapper

@validate_number
def multiply(a, b):
    return a * b

print(multiply(4, 5))

def validate_string(func):
    def wrapper(*args, **kwargs):
        for arg in args:
            if not isinstance(arg, str):
                raise TypeError(f"Argument must be a string")
        for key, value in kwargs.items():
            if not isinstance(value, str):
                raise TypeError(f"Argument {key} must be a string")
        return func(*args, **kwargs)
    return wrapper

@validate_string
def greet(name):
    return f"Hello, {name}!"

print(greet("John"))