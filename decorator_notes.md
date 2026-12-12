# Python Decorators – Interview Preparation Notes

## What is a Decorator?

A **decorator** is a function that takes another function (or class) as input and modifies/extends its behavior without permanently changing it. It "wraps" the original function.

**Key concept:** Decorators are functions that return functions.

---

## Basic Concepts

### 1. Functions as First-Class Objects
```python
def greet():
    return "Hello"

# Functions can be stored, passed, returned
func = greet
print(func())  # Hello
```

### 2. Nested Functions
```python
def outer():
    def inner():
        return "Inside"
    return inner()

outer()  # "Inside"
```

### 3. Returning Functions
```python
def outer():
    def inner():
        return "Inside"
    return inner  # Return the function itself, not call it

f = outer()
print(f())  # "Inside"
```

---

## Simple Decorator Pattern

### Basic Decorator Structure
```python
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

# Equivalent to: say_hello = my_decorator(say_hello)
say_hello()
```

**Output:**
```
Before function call
Hello
After function call
```

---

## Decorators with Arguments

### Decorator that Takes Arguments
```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args {args} and kwargs {kwargs}")
        result = func(*args, **kwargs)
        return result
    return wrapper

@my_decorator
def add(a, b):
    return a + b

add(5, 3)  # Prints: Calling add with args (5, 3) and kwargs {}
```

---

## Common Decorator Examples (Interview Favorites)

### 1. Timing Decorator
```python
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "Done"

slow_function()
```

### 2. Logging Decorator
```python
def log_calls(func):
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
```

### 3. Authentication Decorator
```python
def requires_auth(func):
    def wrapper(user=None):
        if user is None or not user.get("logged_in"):
            return "Access Denied"
        return func(user)
    return wrapper

@requires_auth
def view_profile(user):
    return f"Welcome, {user['name']}"

view_profile({"name": "Alice", "logged_in": True})
view_profile()  # "Access Denied"
```

### 4. Retry Decorator
```python
def retry(max_attempts=3):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    print(f"Attempt {attempt + 1} failed, retrying...")
        return wrapper
    return decorator

@retry(max_attempts=3)
def unstable_function():
    import random
    if random.random() < 0.7:
        raise Exception("Random failure")
    return "Success"
```

### 5. Caching/Memoization Decorator
```python
def memoize(func):
    cache = {}
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper

@memoize
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(10))  # Much faster with caching
```

### 6. Validation Decorator
```python
def validate_positive(func):
    def wrapper(a, b):
        if a < 0 or b < 0:
            raise ValueError("Arguments must be positive")
        return func(a, b)
    return wrapper

@validate_positive
def divide(a, b):
    return a / b

divide(10, 2)  # OK
divide(-5, 2)  # ValueError
```

---

## Decorator with Arguments

### Pattern: Decorator Factory
```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def greet(name):
    print(f"Hello, {name}!")
    return f"Greeted {name}"

greet("Alice")  # Prints "Hello, Alice!" 3 times
```

---

## Using `functools.wraps`

**Important:** Always use `functools.wraps` to preserve function metadata.

```python
import functools

def my_decorator(func):
    @functools.wraps(func)  # Preserves __name__, __doc__, etc.
    def wrapper(*args, **kwargs):
        print("Before")
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def hello():
    """This is a greeting function"""
    return "Hello"

print(hello.__name__)  # "hello" (not "wrapper")
print(hello.__doc__)   # "This is a greeting function"
```

---

## Class Decorators

### Decorator as a Class
```python
class MyDecorator:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        print("Before")
        result = self.func(*args, **kwargs)
        print("After")
        return result

@MyDecorator
def say_hi():
    return "Hi"

say_hi()
```

### Decorating a Class
```python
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
print(p.greet())  # "Hello from Person"
```

---

## Chaining Decorators

```python
def decorator1(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Decorator 1 - Before")
        result = func(*args, **kwargs)
        print("Decorator 1 - After")
        return result
    return wrapper

def decorator2(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Decorator 2 - Before")
        result = func(*args, **kwargs)
        print("Decorator 2 - After")
        return result
    return wrapper

@decorator1
@decorator2
def hello():
    print("Hello!")

hello()
```

**Output:**
```
Decorator 1 - Before
Decorator 2 - Before
Hello!
Decorator 2 - After
Decorator 1 - After
```

---

## Interview Questions & Answers

### Q1: What is a decorator?
**A:** A decorator is a function that takes a function as input and returns a modified version of it without permanently changing the original.

### Q2: What's the difference between `@decorator` and `@decorator()`?
**A:** 
- `@decorator` → decorator is a function
- `@decorator()` → decorator is a function that returns a decorator (decorator factory)

### Q3: Why use `functools.wraps`?
**A:** It preserves the original function's metadata like `__name__`, `__doc__`, and `__annotations__`.

### Q4: Can decorators be stacked?
**A:** Yes. They execute bottom-to-top (when applied) and the wrapping occurs inside-out.

### Q5: What are real-world use cases?
**A:** 
- Logging
- Authentication/authorization
- Caching
- Rate limiting
- Input validation
- Timing/performance monitoring

---

## Quick Reference

| Pattern | Use Case |
|---------|----------|
| Basic decorator | Add behavior to a function |
| Decorator with args | Parameterize decorator behavior |
| Timing decorator | Measure execution time |
| Logging decorator | Track function calls |
| Retry decorator | Retry failed operations |
| Memoization | Cache expensive computations |
| Authentication | Control access |
| Validation | Check input constraints |

---

## Key Takeaways

1. **Decorators are functions that return functions**
2. **Use `@functools.wraps` to preserve metadata**
3. **`*args, **kwargs` make decorators flexible**
4. **Decorator factories use nested functions**
5. **Decorators can be chained**
6. **Both functions and classes can be decorated**
