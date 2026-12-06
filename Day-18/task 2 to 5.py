import io
import contextlib

# --- Task 2: shout Decorator ---
def shout(func):
    def wrapper(*args, **kwargs):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            result = func(*args, **kwargs)
        output = buffer.getvalue()
        for line in output.splitlines():
            print(line.upper())
        return result
    return wrapper

@shout
def greet():
    print("hello world")

print("--- Task 2 ---")
greet()


# --- Task 3: count_calls Decorator ---
def count_calls(func):
    calls = 0
    def wrapper(*args, **kwargs):
        nonlocal calls
        calls += 1
        print(calls)
        return func(*args, **kwargs)
    return wrapper

@count_calls
def display_menu():
    print("Menu displayed")

print("\n--- Task 3 ---")
display_menu()
display_menu()
display_menu()


# --- Task 4: only_positive Decorator ---
def only_positive(func):
    def wrapper(a, b):
        if a < 0 or b < 0:
            print("Negative input not allowed")
            return None
        return func(a, b)
    return wrapper

@only_positive
def add(a, b):
    return a + b

print("\n--- Task 4 ---")
print("Positive (5, 3):", add(5, 3))
print("Negative (-2, 4):", add(-2, 4))


# --- Task 5: greet_with(name) Decorator Factory ---
def greet_with(name):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(f"Hello, {name}! Before execution")
            result = func(*args, **kwargs)
            print(f"Goodbye, {name}! After execution")
            return result
        return wrapper
    return decorator

@greet_with("Student")
def show_report():
    print("Generating report...")

print("\n--- Task 5 ---")
show_report()