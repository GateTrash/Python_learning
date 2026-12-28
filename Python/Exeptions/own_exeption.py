# Создай собственное исключение InvalidPasswordError. Напиши функцию, которая 
# принимает пароль и вызывает это исключение, если длина пароля меньше 8 символов. 
# Обработай его через try/except.

class InvalidPasswordError(Exception): 
    ...
def cheek_password(password: str):
    if len(password) < 8:
        raise InvalidPasswordError
try:
    cheek_password(input("Enter password: "))
except InvalidPasswordError:
    print("Error pasword less than 8 symbols")
else:
    print("Password accepted")