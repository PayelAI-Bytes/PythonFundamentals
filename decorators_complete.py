"""
========================================================================
PYTHON DECORATORS - COMPLETE GUIDE WITH NOTES AND CODE
Interview Preparation - All Concepts in One File
========================================================================
"""

import functools
import time

# ========================================================================
# CONCEPT 1: WHAT IS A DECORATOR?
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 1: WHAT IS A DECORATOR?")
print("="*70)

"""
NOTES:
- A decorator is a function that takes another function as input
- It modifies/extends that function's behavior without permanently changing it
- Decorators use the "wrapper" pattern
- They are a form of FUNCTIONAL COMPOSITION

KEY IDEA: Decorators wrap functions to add functionality before/after execution
"""

# Basic structure
def simple_decorator(func):
    def wrapper():
        print("  [BEFORE] Function is about to run")
        result = func()
        print("  [AFTER] Function has finished")
        return result
    return wrapper

@simple_decorator
def greet():
    print("  Hello!")
    return "Done"

print("\nExample: Basic Decorator")
greet()

# ========================================================================
# CONCEPT 2: FUNCTIONS AS FIRST-CLASS OBJECTS
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 2: FUNCTIONS AS FIRST-CLASS OBJECTS")
print("="*70)

"""
NOTES:
- In Python, functions are objects
- They can be stored in variables
- They can be passed as arguments
- They can be returned from other functions
- This is the foundation of decorators
"""

# Functions stored in variables
def say_hello():
    return "Hello"

func_reference = say_hello
print(f"  Function stored: {func_reference()}")

# Functions passed as arguments
def call_function(f):
    return f()

print(f"  Function as argument: {call_function(say_hello)}")

# Functions returned from functions
def get_function():
    def inner():
        return "I'm from inner"
    return inner

new_func = get_function()
print(f"  Function returned: {new_func()}")

# ========================================================================
# CONCEPT 3: NESTED FUNCTIONS & CLOSURES
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 3: NESTED FUNCTIONS & CLOSURES")
print("="*70)

"""
NOTES:
- A nested function is a function defined inside another function
- A closure is a nested function that "remembers" variables from outer scope
- Decorators rely heavily on closures to store reference to the original function
"""

def outer(x):
    def inner(y):
        return x + y  # inner "remembers" x (closure)
    return inner

add_5 = outer(5)
print(f"  Closure example: 5 + 3 = {add_5(3)}")

# ========================================================================
# CONCEPT 4: DECORATOR PATTERN - WITH *args, **kwargs
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 4: DECORATOR PATTERN - FLEXIBLE WITH *args, **kwargs")
print("="*70)

"""
NOTES:
- *args   = captures positional arguments as tuple
- **kwargs = captures keyword arguments as dictionary
- Using both makes decorator work with ANY function signature
- Always use this pattern for flexible decorators

PATTERN:
    def my_decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # code before
            result = func(*args, **kwargs)
            # code after
            return result
        return wrapper
"""

def flexible_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"  Calling: {func.__name__}")
        print(f"    Args: {args}")
        print(f"    Kwargs: {kwargs}")
        result = func(*args, **kwargs)
        return result
    return wrapper

@flexible_decorator
def add(a, b):
    return a + b

@flexible_decorator
def greet_person(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print("\nExample 1: Two positional args")
print(f"  Result: {add(5, 3)}")

print("\nExample 2: One positional, one keyword arg")
print(f"  Result: {greet_person('Alice', greeting='Hi')}")

# ========================================================================
# CONCEPT 5: PRACTICAL DECORATOR - TIMING
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 5: PRACTICAL DECORATOR - TIMING")
print("="*70)

"""
NOTES:
- Measures how long a function takes to execute
- Use case: Performance monitoring
- Real world: Profiling APIs, database queries

INTERVIEW Q: Why would you use a timing decorator?
ANSWER: To monitor performance without modifying the function code
"""

def timer_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        elapsed = end - start
        print(f"  ⏱️  {func.__name__} took {elapsed:.4f} seconds")
        return result
    return wrapper

@timer_decorator
def slow_task():
    time.sleep(0.5)
    return "Completed"

print("\nExample: Measuring execution time")
slow_task()

# ========================================================================
# CONCEPT 6: PRACTICAL DECORATOR - LOGGING
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 6: PRACTICAL DECORATOR - LOGGING")
print("="*70)

"""
NOTES:
- Logs function calls and returns
- Use case: Debugging, auditing, tracking
- Real world: API logging, user action tracking

INTERVIEW Q: What information should a logging decorator capture?
ANSWER: Function name, arguments, return value, timestamp, errors
"""

def logger_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"  📝 CALL: {func.__name__}({args}, {kwargs})")
        result = func(*args, **kwargs)
        print(f"  📝 RETURN: {func.__name__} → {result}")
        return result
    return wrapper

@logger_decorator
def calculate(x, y):
    return x * y

print("\nExample: Function call logging")
calculate(4, 5)

# ========================================================================
# CONCEPT 7: PRACTICAL DECORATOR - VALIDATION
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 7: PRACTICAL DECORATOR - VALIDATION")
print("="*70)

"""
NOTES:
- Validates input before function executes
- Use case: Input sanitization, type checking
- Real world: API endpoints, form validation

INTERVIEW Q: Why validate in a decorator vs inside the function?
ANSWER: Separation of concerns - keeps validation logic separate
"""

def validate_positive(func):
    @functools.wraps(func)
    def wrapper(a, b):
        if a < 0 or b < 0:
            raise ValueError(f"  ❌ Arguments must be positive!")
        result = func(a, b)
        print(f"  ✓ Validation passed")
        return result
    return wrapper

@validate_positive
def divide(a, b):
    return a / b

print("\nExample: Input validation")
try:
    print(f"  Result: {divide(10, 2)}")
except ValueError as e:
    print(e)

try:
    print(f"  Result: {divide(-5, 2)}")
except ValueError as e:
    print(e)

# ========================================================================
# CONCEPT 8: PRACTICAL DECORATOR - AUTHENTICATION
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 8: PRACTICAL DECORATOR - AUTHENTICATION")
print("="*70)

"""
NOTES:
- Controls access to functions based on user credentials
- Use case: Authorization, access control
- Real world: Web APIs, admin panels

INTERVIEW Q: How would you apply authentication decorator to multiple routes?
ANSWER: Stack the decorator on each protected function/route
"""

def require_auth(func):
    @functools.wraps(func)
    def wrapper(user=None):
        if user is None or not user.get("logged_in"):
            return "  🚫 ACCESS DENIED - Please login"
        print(f"  ✓ User '{user['name']}' authenticated")
        return func(user)
    return wrapper

@require_auth
def view_admin_panel(user):
    return f"  Welcome to admin panel, {user['name']}"

print("\nExample: Authentication check")
print(view_admin_panel())  # No user
print(view_admin_panel({"name": "Alice", "logged_in": True}))  # Valid user

# ========================================================================
# CONCEPT 9: PRACTICAL DECORATOR - CACHING/MEMOIZATION
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 9: PRACTICAL DECORATOR - CACHING/MEMOIZATION")
print("="*70)

"""
NOTES:
- Stores results of expensive computations
- Returns cached result if function called again with same arguments
- Use case: Performance optimization
- Real world: API responses, database queries, fibonacci

INTERVIEW Q: When should you use memoization?
ANSWER: When function is pure (same input = same output) and called repeatedly
"""

def memoize(func):
    cache = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            print(f"  💾 Computing {func.__name__}{args}...")
            cache[args] = func(*args)
        else:
            print(f"  ⚡ Cache HIT for {func.__name__}{args}")
        return cache[args]
    return wrapper

@memoize
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print("\nExample: Memoization speeds up recursive function")
print(f"  Result: {fibonacci(5)}")
print("  (Calling again...)")
print(f"  Result: {fibonacci(5)}")

# ========================================================================
# CONCEPT 10: PRACTICAL DECORATOR - RETRY LOGIC
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 10: PRACTICAL DECORATOR - RETRY LOGIC")
print("="*70)

"""
NOTES:
- Retries a function if it fails (raises exception)
- Useful for handling temporary failures
- Use case: Network requests, API calls, flaky operations
- Real world: Database connections, web scraping

INTERVIEW Q: What's the difference between retry and circuit breaker?
ANSWER: Retry attempts again; circuit breaker stops trying after threshold
"""

def retry(max_attempts=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        print(f"  💥 Failed after {max_attempts} attempts")
                        raise
                    print(f"  🔄 Attempt {attempt + 1} failed, retrying...")
        return wrapper
    return decorator

call_count = 0

@retry(max_attempts=3)
def unstable_api():
    global call_count
    call_count += 1
    if call_count < 3:
        raise ConnectionError("Network error")
    return "Success!"

print("\nExample: Retry on failure")
call_count = 0
result = unstable_api()
print(f"  Result: {result}")

# ========================================================================
# CONCEPT 11: DECORATOR WITH ARGUMENTS (FACTORY PATTERN)
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 11: DECORATOR WITH ARGUMENTS (FACTORY PATTERN)")
print("="*70)

"""
NOTES:
- Decorator that takes parameters
- Three levels of nesting: decorator_factory → decorator → wrapper
- Use case: Customizing decorator behavior

PATTERN:
    def decorator_factory(param):              # Level 1: Accept parameters
        def decorator(func):                   # Level 2: Accept function
            @functools.wraps(func)
            def wrapper(*args, **kwargs):      # Level 3: Wrapper
                # Use param, func, args, kwargs
                return func(*args, **kwargs)
            return wrapper
        return decorator

USAGE: @decorator_factory(param)
"""

def repeat(times):
    """Decorator that repeats function execution"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print(f"  Repeating '{func.__name__}' {times} times:")
            for i in range(times):
                print(f"    Iteration {i+1}: ", end="")
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def say_hello():
    print("Hello!")

print("\nExample: Decorator with arguments")
say_hello()

# ========================================================================
# CONCEPT 12: FUNCTOOLS.WRAPS - PRESERVING METADATA
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 12: FUNCTOOLS.WRAPS - PRESERVING METADATA")
print("="*70)

"""
NOTES:
- @functools.wraps copies metadata from original function to wrapper
- Without it, wrapper.__name__ = 'wrapper' (wrong!)
- With it, wrapper.__name__ = original function name (correct!)
- Preserves: __name__, __doc__, __annotations__, __module__, etc.

INTERVIEW Q: Why is functools.wraps important?
ANSWER: Without it, introspection breaks (debuggers, documentation tools)

ALWAYS USE: @functools.wraps(func)
"""

# Without wraps
def bad_decorator(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

# With wraps
def good_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@bad_decorator
def function_bad():
    """This is function_bad"""
    pass

@good_decorator
def function_good():
    """This is function_good"""
    pass

print("\nComparison - WITHOUT functools.wraps:")
print(f"  __name__: {function_bad.__name__} (WRONG - says 'wrapper')")
print(f"  __doc__: {function_bad.__doc__} (WRONG - is None)")

print("\nComparison - WITH functools.wraps:")
print(f"  __name__: {function_good.__name__} (CORRECT)")
print(f"  __doc__: {function_good.__doc__} (CORRECT)")

# ========================================================================
# CONCEPT 13: CLASS-BASED DECORATORS
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 13: CLASS-BASED DECORATORS")
print("="*70)

"""
NOTES:
- Decorators can be classes, not just functions
- Class must implement __init__ (store function) and __call__ (wrapper logic)
- Useful when decorator needs to maintain state
- Less common than function decorators but good to know

PATTERN:
    class MyDecorator:
        def __init__(self, func):
            self.func = func
        
        def __call__(self, *args, **kwargs):
            # wrapper logic
            return self.func(*args, **kwargs)
"""

class CountCalls:
    """Class-based decorator that counts function calls"""
    def __init__(self, func):
        self.func = func
        self.call_count = 0

    def __call__(self, *args, **kwargs):
        self.call_count += 1
        print(f"  📊 Call #{self.call_count} to {self.func.__name__}")
        return self.func(*args, **kwargs)

@CountCalls
def my_function():
    return "Done"

print("\nExample: Class-based decorator with state")
my_function()
my_function()
my_function()

# ========================================================================
# CONCEPT 14: DECORATING CLASSES
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 14: DECORATING CLASSES")
print("="*70)

"""
NOTES:
- Decorators can decorate classes, not just functions
- Use case: Adding methods, modifying class behavior, dataclass-like behavior
- Real world: Django models, SQLAlchemy models, dataclasses

PATTERN:
    def class_decorator(cls):
        # modify cls
        return cls
    
    @class_decorator
    class MyClass:
        pass
"""

def add_greeting(cls):
    """Decorator that adds a greeting method to a class"""
    def greet(self):
        return f"Hello from {self.__class__.__name__}!"
    cls.greet = greet
    return cls

@add_greeting
class Person:
    def __init__(self, name):
        self.name = name

print("\nExample: Decorating a class")
person = Person("Alice")
print(f"  {person.greet()}")

# ========================================================================
# CONCEPT 15: CHAINING DECORATORS
# ========================================================================
print("\n" + "="*70)
print("CONCEPT 15: CHAINING DECORATORS")
print("="*70)

"""
NOTES:
- Multiple decorators can be applied to same function
- Execution order: Bottom to top when applying, inside-out for wrapping
- Each decorator wraps the result of the previous one

PATTERN:
    @decorator_1
    @decorator_2
    @decorator_3
    def func():
        pass
    
    # Equivalent to:
    func = decorator_1(decorator_2(decorator_3(func)))
    
    # Execution order: decorator_3 → decorator_2 → decorator_1
"""

def decorator_a(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("  [A] Before")
        result = func(*args, **kwargs)
        print("  [A] After")
        return result
    return wrapper

def decorator_b(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("  [B] Before")
        result = func(*args, **kwargs)
        print("  [B] After")
        return result
    return wrapper

def decorator_c(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("  [C] Before")
        result = func(*args, **kwargs)
        print("  [C] After")
        return result
    return wrapper

@decorator_a
@decorator_b
@decorator_c
def chained_function():
    print("  [MAIN FUNCTION]")

print("\nExample: Multiple decorators (applied bottom to top)")
chained_function()

print("\nExecution order: C → B → A → MAIN → A → B → C")

# ========================================================================
# INTERVIEW Q&A SUMMARY
# ========================================================================
print("\n" + "="*70)
print("INTERVIEW Q&A SUMMARY")
print("="*70)

qa_pairs = [
    ("What is a decorator?", 
     "A function that takes a function, adds behavior, returns wrapper"),
    
    ("Why use decorators?", 
     "DRY principle, separation of concerns, code reusability"),
    
    ("What's @functools.wraps for?",
     "Preserves original function's metadata (__name__, __doc__)"),
    
    ("Difference between @decorator vs @decorator()?",
     "@decorator: takes function directly. @decorator(): decorator factory"),
    
    ("Can decorators be stacked?",
     "Yes! Multiple decorators execute bottom-up, wrap inside-out"),
    
    ("Can you decorate classes?",
     "Yes! Use same pattern but take cls instead of func"),
    
    ("Use cases for decorators?",
     "Logging, timing, caching, validation, auth, retry logic, etc."),
    
    ("What's a decorator factory?",
     "A decorator that takes parameters: @decorator(args)"),
    
    ("Class-based vs function decorators?",
     "Function: simpler, common. Class: when state is needed"),
    
    ("Real-world examples?",
     "Flask @app.route, @property, @staticmethod, Django @login_required"),
]

for i, (question, answer) in enumerate(qa_pairs, 1):
    print(f"\nQ{i}: {question}")
    print(f"A{i}: {answer}")

# ========================================================================
# KEY TAKEAWAYS
# ========================================================================
print("\n" + "="*70)
print("KEY TAKEAWAYS")
print("="*70)

takeaways = [
    "1. Decorators = functions that wrap other functions",
    "2. Use *args, **kwargs for flexibility",
    "3. ALWAYS use @functools.wraps",
    "4. Common use cases: logging, timing, caching, validation, auth",
    "5. Decorator factory = decorator that takes parameters",
    "6. Decorators can be stacked (bottom-to-top execution)",
    "7. Can decorate both functions AND classes",
    "8. Real Python uses decorators everywhere (Flask, Django, etc.)",
    "9. Understand closures to understand decorators",
    "10. Practice implementing decorators for interview prep",
]

for takeaway in takeaways:
    print(f"  ✓ {takeaway}")

print("\n" + "="*70)
print("END OF DECORATOR GUIDE")
print("="*70)
