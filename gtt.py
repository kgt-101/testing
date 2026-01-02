#!/usr/bin/env python3
"""
Simple interactive script: greet, factorial, fibonacci, quit.
Save as gtt.py and run with: python gtt.py
"""

def greet():
    name = input("Enter your name: ").strip()
    if not name:
        name = "there"
    print(f"Hello, {name}!")

def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def get_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Please enter a valid integer.")

def main():
    actions = {
        "1": ("Greet me", greet),
        "2": ("Factorial", lambda: print(factorial(get_int("Enter non-negative integer: ")))),
        "3": ("Fibonacci", lambda: print(fibonacci(get_int("Enter non-negative integer: ")))),
        "4": ("Quit", None),
    }

    while True:
        print("\nChoose an action:")
        for k, (desc, _) in actions.items():
            print(f" {k}. {desc}")
        choice = input("> ").strip()
        if choice not in actions:
            print("Invalid choice.")
            continue
        if choice == "4":
            print("Goodbye.")
            break
        _, func = actions[choice]
        try:
            func()
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()