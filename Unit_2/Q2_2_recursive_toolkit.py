# Name: Chandramani Patel
# ERP: RU-25-10426
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if len(values) == 0:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target):
    if not values:
        return -1
    mid = len(values) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values[:mid], target)
    result = binary_search(values[mid + 1:], target)
    return -1 if result == -1 else mid + 1 + result

def greet(name="Student"):
    global operations
    operations += 1
    print("Hello", name)

def show_details(name, course):
    print("Name:", name, "Course:", course)

print("1. Fibonacci")
print("2. Factorial")
print("3. Recursive list sum")
print("4. Recursive binary search")
print("5. Data transformation pipeline")
print("6. Function arguments and scope")

choice = int(input("Enter choice: "))

if choice == 1:
    n = int(input("Enter number of terms: "))
    for i in range(n):
        print(fibonacci(i), end=" ")
elif choice == 2:
    n = int(input("Enter a number: "))
    print("Factorial:", factorial(n))
elif choice == 3:
    values = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print("Sum:", recursive_sum(values))
elif choice == 4:
    values = sorted(list(map(int, input("Enter sorted numbers: ").split())))
    target = int(input("Enter value to search: "))
    print("Index:", binary_search(values, target))
elif choice == 5:
    values = list(map(int, input("Enter numbers: ").split()))
    clean = list(filter(lambda x: x >= 0, values))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    squared = list(map(lambda x: x * x, evens))
    discounted = list(map(lambda x: x * 0.90, squared))
    print("Non-negative:", clean)
    print("Even numbers:", evens)
    print("Squared values:", squared)
    print("Discounted squared values:", discounted)
elif choice == 6:
    greet()
    greet("Aman")
    show_details(course="Python", name="Aman")
    print("Total operations:", operations)
else:
    print("Invalid choice")
