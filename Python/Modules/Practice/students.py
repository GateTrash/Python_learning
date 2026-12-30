
def calculate_average(scores: list[int]) -> float:
    try:
        arithmetic_mean = sum(int(scores)) / len(scores) 
    except ZeroDivisionError:
        print("Empty scores list")
    return arithmetic_mean

def get_best_student(students: list[dict]) -> tuple:
    best_student = {
        "name": students[0]["name"],
        "score": calculate_average(students[0]["scores"]) 
        }
    for student in students:
        mean_score = calculate_average(student)
        if best_student["score"] < mean_score:
            best_student["score"] = mean_score
            best_student["name"] = student["name"]
    return best_student

students = [
    {"name": "Alex", "scores": [90, 85, 95]},
    {"name": "Maria", "scores": [95, 100, 90]},
    {"name": "John", "scores": [70, 75, 80]},
    {"name": "James", "scores": [90, 75, 80]}
]
get_best_student(students)