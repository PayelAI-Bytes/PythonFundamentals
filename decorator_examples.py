"""
Python Decorators - Runnable Examples for Interview Prep
"""

import functools
import time

print("=" * 60)
print("1. BASIC DECORATOR")
print("=" * 60)

def my_decorator(func):
    def wrapper():
        print("Before function call")
        result = func()
        print("After function call")
        return result
    return wrapper

@my_decorator
def say_hello():
    return "Hello"

say_hello()

print("\n" + "=" * 60)
print("2. DECORATOR WITH ARGUMENTS")
print("=" * 60)

def greet_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args {args} and kwargs {kwargs}")
        result = func(*args, **kwargs)
        return result
    return wrapper

@greet_decorator
def add(a, b):
    return a + b

print(add(5, 3))

print("\n" + "=" * 60)
print("3. TIMING DECORATOR")
print("=" * 60)

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.5)
    return "Done"

slow_function()

print("\n" + "=" * 60)
print("4. LOGGING DECORATOR")
print("=" * 60)

def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}({args}, {kwargs})")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@log_calls
def multiply(a, b):
    return a * b

multiply(3, 4)

print("\n" + "=" * 60)
print("5. CACHING/MEMOIZATION DECORATOR")
print("=" * 60)

def memoize(func):
    cache = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            print(f"Computing {func.__name__}{args}")
            cache[args] = func(*args)
        else:
            print(f"Cache hit for {func.__name__}{args}")
        return cache[args]
    return wrapper

@memoize
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(5))
print(fibonacci(5))  # This will be cached

print("\n" + "=" * 60)
print("6. VALIDATION DECORATOR")
print("=" * 60)

def validate_positive(func):
    @functools.wraps(func)
    def wrapper(a, b):
        if a < 0 or b < 0:
            raise ValueError("Arguments must be positive")
        return func(a, b)
    return wrapper

@validate_positive
def divide(a, b):
    return a / b

print(divide(10, 2))
try:
    print(divide(-5, 2))
except ValueError as e:
    print(f"Error: {e}")

print("\n" + "=" * 60)
print("7. REPEAT DECORATOR (With Arguments)")
print("=" * 60)

def repeat(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            results = []
            for _ in range(times):
                result = func(*args, **kwargs)
                results.append(result)
            return results
        return wrapper
    return decorator

@repeat(times=3)
def greet(name):
    print(f"Hello, {name}!")
    return f"Greeted {name}"

greet("Alice")

print("\n" + "=" * 60)
print("8. AUTHENTICATION DECORATOR")
print("=" * 60)

def requires_auth(func):
    @functools.wraps(func)
    def wrapper(user=None):
        if user is None or not user.get("logged_in"):
            return "Access Denied"
        return func(user)
    return wrapper

@requires_auth
def view_profile(user):
    return f"Welcome, {user['name']}"

print(view_profile({"name": "Alice", "logged_in": True}))
print(view_profile())

print("\n" + "=" * 60)
print("9. CLASS-BASED DECORATOR")
print("=" * 60)

class CountCalls:
    def __init__(self, func):
        self.func = func
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"Call #{self.count} to {self.func.__name__}")
        return self.func(*args, **kwargs)

@CountCalls
def say_name(name):
    return f"Hello {name}"

print(say_name("Alice"))
print(say_name("Bob"))
print(say_name("Charlie"))

print("\n" + "=" * 60)
print("10. DECORATING A CLASS")
print("=" * 60)

def add_greet_method(cls):
    def greet(self):
        return f"Hello from {self.__class__.__name__}"
    cls.greet = greet
    return cls

@add_greet_method
class Person:
    def __init__(self, name):
        self.name = name

p = Person("Alice")
print(p.greet())

print("\n" + "=" * 60)
print("11. CHAINING DECORATORS")
print("=" * 60)

def decorator_a(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("A - Before")
        result = func(*args, **kwargs)
        print("A - After")
        return result
    return wrapper

def decorator_b(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("B - Before")
        result = func(*args, **kwargs)
        print("B - After")
        return result
    return wrapper

@decorator_a
@decorator_b
def hello():
    print("Hello!")

hello()

print("\n" + "=" * 60)
print("12. RETRY DECORATOR")
print("=" * 60)

def retry(max_attempts=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        print(f"Failed after {max_attempts} attempts")
                        raise
                    print(f"Attempt {attempt + 1} failed, retrying...")
        return wrapper
    return decorator

attempt_count = 0

@retry(max_attempts=3)
def unstable_function():
    global attempt_count
    attempt_count += 1
    if attempt_count < 3:
        raise Exception(f"Attempt {attempt_count} failed")
    return "Success!"

try:
    print(unstable_function())
except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 60)
print("13. FUNCTOOLS.WRAPS - Preserving Metadata")
print("=" * 60)

def decorator_without_wraps(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

def decorator_with_wraps(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@decorator_without_wraps
def func1():
    """This is func1"""
    pass

@decorator_with_wraps
def func2():
    """This is func2"""
    pass

print(f"Without wraps: __name__ = {func1.__name__}, __doc__ = {func1.__doc__}")
print(f"With wraps:    __name__ = {func2.__name__}, __doc__ = {func2.__doc__}")

print("\n" + "=" * 60)
print("All examples completed!")
print("=" * 60)
