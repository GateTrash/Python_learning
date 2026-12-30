import score_validate as validate
import students as sdnt

students = [
    {"name": "Alex", "scores": [90, 85, 95]},
    {"name": "Maria", "scores": [95, 100, 90]},
    {"name": "John", "scores": [70, 75, 80]},
    {"name": "James", "scores": [90, 75, 80]}
]
for student in students:
        try:
            for score in student["scores"]:
                result = validate.score_validate(score)
                if result:
                    print("score correct!")
                else:
                    print("score incorrect!")
        except KeyError:
            print("Scores list not found")
print(sdnt.get_best_student(students)) 
