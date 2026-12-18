# Name: Chandramani Patel
# ERP: RU-25-10426 
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator

import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\\n1.Add  2.Subtract  3.Multiply  4.Divide")
    print("5.Power  6.Square root  7.Logarithm  8.Sine")
    print("9.Show history  0.Exit")
    choice = input("Enter choice: ")

    if choice == "0":
        print("Calculator closed.")
        break

    try:
        if choice in ["1", "2", "3", "4", "5"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            if choice == "1":
                result = a + b
            elif choice == "2":
                result = a - b
            elif choice == "3":
                result = a * b
            elif choice == "4":
                result = a / b
            else:
                result = a ** b
        elif choice == "6":
            a = float(input("Enter number: "))
            if a < 0:
                raise NegativeSqrtError("Square root of negative number is not allowed")
            result = math.sqrt(a)
        elif choice == "7":
            a = float(input("Enter number: "))
            result = math.log(a)
        elif choice == "8":
            a = float(input("Enter angle in degrees: "))
            result = math.sin(math.radians(a))
        elif choice == "9":
            print("Calculation history:", history)
            continue
        else:
            print("Invalid choice")
            continue

        print("Result:", result)
        history.append((choice, result))

    except ValueError:
        print("Error: Please enter a valid number.")
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Number is too large.")
    except (NegativeSqrtError, ValueError) as e:
        print("Error:", e)
    except Exception as e:
        print("Error:", e)
    else:
        print("Calculation completed successfully.")
    finally:
        print("Audit: Operation attempt finished.")
