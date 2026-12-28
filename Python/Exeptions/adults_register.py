# Дан список словарей с пользователями, их возрастом и баллами. 
# С помощью Dictionary или List Comprehension получи имена пользователей 
# старше 18 лет с баллами не ниже 70. Затем обработай возможную ошибку, 
# если в данных отсутствует нужный ключ.
students = [
    {"name": "Alex", "age": 17, "score": 90},
    {"name": "Maria", "age": 16, "score": 85},
    {"name": "John", "age": 19},
    {"name": "Kate", "age": 17, "score": 95}
]
good_students = []
for student in students:
    try:    
        if student["age"] >= 17 and student["score"] >= 80:
            good_students.append(student["name"])
    except KeyError:
        print("required key is missing")
print(good_students)
student_scores = {student["name"]: student["score"]
    for student in students
    if student["age"] >= 17 and student.get("score", 0) >= 80}
print(student_scores)
