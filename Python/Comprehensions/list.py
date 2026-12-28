# 1)
squared_numbers = [number ** 2 for number in range(1,21) if number % 2 == 0] 
print(squared_numbers)
# 2)
languages = ['python', 'java', 'csharp', 'javascript']
languages_length = [len(language) for language in languages]
print(languages_length)
# доп задание:
numbers = [-10, -5, 0, 5, 10, 15, 20]
positive_numbers = [item for item in numbers if item >= 0]
print(f"positive numbers: {positive_numbers}")
modified_numbers = [number if number > 0 else 0 for number in numbers ]
print(f"modified numbers: {modified_numbers}")
# доп задание:
numbers = [3, -7, 12, -2, 0, 8, -15]
absolute_numbers = [number 
                    if number > 0  
                    else number * -1 
                    for number in numbers]
print(f"Absolute numbers: {absolute_numbers}")
labels = [
            "Positive" if number > 0 
            else "Negative" if number < 0 
            else "Zero" 
            for number in numbers
            ]
print(labels)
