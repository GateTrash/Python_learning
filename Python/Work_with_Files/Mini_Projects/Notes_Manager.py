from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
NOTES_DIR = BASE_DIR / "Notes"

# Создание заметки.+
# Просмотр всех заметок.
# Поиск заметки по номеру. +- search mode ready!
# Удаление заметки.
# Редактирование заметки.
# Хранение заметок в отдельных текстовых файлах.

#---------------------------------------------------
# note modes:

def edit_mode():
    print("Edit mode active!") # debug

    while True:
        break

def view_mode():
    print("View mode active!") #
    print("view mode in development!")

def search_mode():
    print("Search mode active!") # debug
    print(
        f"You can found the note at unique number,",
        "or you can find note at name"
        )
    while True:
        request = input("Enter request: ").lower()
        print("found results: \n")

        for item in all_notes: 
            result = item.find(request)
            if result >= 0:
                print(f"{item}")
                print(request)
        print("\ncontinue? yes - 'y'; no - 'n'")
        request = input().lower()

        if request == "n":
            break

        elif request != "y":
            print("unknow command. forced to continue")

def delete_mode():
    while True:
        is_sure = input("Are you sure? yes - 'y'; no - 'n'").lower()
        if is_sure == "y":
            delete = NOTES_DIR / (selected_note + ".txt")
            delete.unlink()
            all_notes.clear()
            for file in NOTES_DIR.glob("*.txt"):
                    all_notes.append(file.stem)
            break
        elif is_sure == "n":
            break
        else:
            print("unknow command")
# -------------------------------------------------
# functions output:

#----------------------------------------------------
# select functions:
def select_note():
    while True:
        print("Your notes:")
        for item in all_notes:
            print(item)
        print()
        print("Select a note from existing ones. or create new - /c ; search mode - /s")
        note_selected = input("you choise?: ").lower()

        if note_selected in all_notes:
            print("yep")
            return note_selected
        
        elif note_selected == "/s":
            search_mode()
        elif note_selected == "/c":
            new_note = input("name new note: ").lower()
            create_note(new_note)
            return new_note
        else:
            print(
            "Not found this note.",
            "Do you want to create new one?.",
            "yes - 'y'; no - 'n'"
            )
            while True:
                shoice = input().lower()
                if shoice == "y":
                    create_note(note_selected)
                    break
                elif shoice == "n":
                    break
                else:
                    print("unknow command")


def select_mode():
    while True:
        print(
             "Shoose mode: edit mode - 'e'; delete mode - 'd';",
             "view mode - 'v'; back - 'b'"
             )
        shoose_mode = input().lower()

        if shoose_mode == "e":
            edit_mode()
            break
        elif shoose_mode == "d":
            delete_mode(selected_note)
            break
        elif shoose_mode == "v":
            view_mode()
            break
        elif shoose_mode == "b":
            return
        else:
            print("unknow command")

def create_note(name: str):
    name.lower()
    open((NOTES_DIR / (name + ".txt")), "w", encoding="utf-8")
    all_notes.clear()
    for file in NOTES_DIR.glob("*.txt"):
            all_notes.append(file.stem)
#--------------------------------------------------------
# initialisation:

NOTES_DIR.mkdir(exist_ok=True, parents=True)
all_notes = []
for file in NOTES_DIR.glob("*.txt"):
    all_notes.append(file.stem)

#-------------------------------------------------------
# Main menu:

print("Welcome in notes manager!")
while True:

    if len(all_notes) > 0:
        selected_note = select_note()
        print(f"selected note: '{selected_note}'")
        select_mode()

    else:
        print("it looks like you dont have a notes. lets create new note!")
        new_note = input("name new note: ").lower()
        create_note(new_note)
        