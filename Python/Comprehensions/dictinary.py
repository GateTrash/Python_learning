
students = {"Alex": 90, "James": 40, "Jonn": 70, "Mike": 85, "Ally": 45}
good_students = {name: grade + 5 
                 for name, grade in students.items() 
                 if grade >= 80
                }
print(good_students)
# Set:
numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6]
even_squares = {item ** 2 
                for item in numbers 
                if item % 2 == 0}
print(even_squares)