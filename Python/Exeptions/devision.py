# 5)
try:
    first_number = int(input("Enter first number: "))
    second_number = int(input("Enter second number: "))
    result = first_number / second_number
    
except ValueError:
    print("Input error")
except ZeroDivisionError:
    print("Cannot division by zero")
else:
    print(result)