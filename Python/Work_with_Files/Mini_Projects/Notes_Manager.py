from datetime import datetime
from pathlib import Path
import uuid

BASE_DIR = Path(__file__).parent.parent
NOTES_DIR = BASE_DIR / "Notes"


def main():
    # initialisation:

    NOTES_DIR.mkdir(exist_ok=True, parents=True)
    all_notes = []
    update_notes_list(all_notes)
    # main
    print("Welcome in notes manager!")
    while True:
        if len(all_notes) > 0:
            selected_note = select_note(all_notes, NOTES_DIR)
            if selected_note == "/q":
                return
            print(f"selected note: '{selected_note}'")
            select_mode()

        else:
            print("it looks like you dont have a notes. lets create new note!")
            new_note = input("name new note: ").lower()
            create_note(new_note)
            for file in NOTES_DIR.glob("*.txt"):
                all_notes.append(file.stem)
#---------------------------------------------------
# note modes:

def edit_mode(selected_note: str, NOTES_DIR: Path):
    with open((NOTES_DIR / (selected_note + ".txt")), "r", encoding="utf-8") as file:
        content = file.read()

    unique_number = content[0:content.find("\n")]
    text_point = content.find("/txt") 
    title_point = content.find("/tl") 

    while True:
        part = input("Change editing part: title - 'tl'; text - 'txt', quit - 'q'\n")
        if part == "q":
            return
        
        elif part == "txt":
            while True:
                mode = input("edit - 'e'; or add to the end - 'a'; back - 'b'\n")

                if mode == "b":
                    break

                elif mode == "e":
                    text = "/txt "
                    text += input("Enter new text: ") + "\n"
                    title = content[title_point:text_point]
                    mode = "q"
                    break

                elif mode == "a": 
                    title = content[title_point:text_point]
                    text = content[text_point:content.find("/dt")]
                    text += input("Enter text: ") + "\n"
                    mode = "q"
                    break

                else:
                    print("Unknow command, try again")
                    continue

        elif part == "tl":
            while True:
                mode = input("edit - 'e'; or add to the end - 'a'; back - 'b'\n")

                if mode == "b":
                    break

                elif mode == "e":
                    title = "/tl "
                    title += input("Enter new title: ") + "\n"
                    text = content[text_point:content.find("/dt")]
                    mode = "q"
                    break

                elif mode == "a": 
                    title = content[title_point:text_point]
                    text = content[text_point:content.find("/dt")]
                    title += input("Enter title: ") + "\n"
                    mode = "q"
                    break
        else:
            print("Unknow command, try again")

        if mode == "q":
            break

    with open((NOTES_DIR / (selected_note + ".txt")), "w", encoding="utf-8") as file:
        date_now = datetime.now().strftime("%Y-%m-%d")
        file.write(f"{unique_number}\n")
        file.write(f"{title}")
        file.write(f"{text}")
        file.write("/dt " + date_now)


def view_mode(selected_note: str, NOTES_DIR: Path):
    with open(NOTES_DIR /(selected_note + ".txt"), 'r',encoding="utf-8")as file:
        content = file.read()

    text_point = content.find("/txt") 
    title_point = content.find("/tl")
    date_point = content.find("/dt")

    title = content[title_point+3:text_point]
    text = content[text_point+4:date_point]
    date = content[date_point+3:]
            
    print(f"title:{title}")
    print(f"text:{text}")
    print(f"date:{date}")
    input("press any key to continue: ")


def search_mode(all_notes: list, NOTES_DIR: Path):
    while True:
        print(
             f"You can found the note at unique number - 'u',",
             "or you can find note at name - 'n', quit - 'q'"
             )
        name_or_number = input("")

        if name_or_number == "n":
            while True:
                request = input("Enter request: ").lower()
                if len(request) < 1: 
                    print("impossible to find anything")
                    continue

                print("found results: \n")

                for item in all_notes: 
                    result = item.find(request)
                    if result >= 0:
                        print(f"{item}")

                print("\ncontinue? yes - 'y'; no - 'n'")
                request = input().lower()

                if request == "n":
                    break

                elif request != "y":
                    print("unknow command. forced to continue")

        elif name_or_number == "u":
            all_ids = {}
            for name in all_notes:
                with open(NOTES_DIR / (name + ".txt"), 'r') as file:
                    all_ids[file.readline().strip('\n')] = name 

            while True:
                request = input("Enter unique number: ").lower()
                if len(request) < 1: 
                    print("impossible to find anything")
                    continue

                print("found results: \n")
                for number,note in all_ids.items():
                    result = number.find(request)
                    if result >= 0:
                        print(note)

                print("\ncontinue? yes - 'y'; no - 'n'")
                request = input().lower()

                if request == "n":
                    break
                elif request == "y":
                    continue
                else:
                    print("unknow command. forced to continue")

        elif name_or_number == "q":
            return
        
        else:
            print("unknow command, try again")


def delete_mode(selected_note: str, NOTES_DIR: Path):
    while True:
        is_sure = input("Are you sure? yes - 'y'; no - 'n'").lower()

        if is_sure == "y":
            delete = NOTES_DIR / (selected_note + ".txt")
            delete.unlink()
            break

        elif is_sure == "n":
            break
        else:
            print("unknow command")

#----------------------------------------------------
# select functions:

def select_note(all_notes: list, NOTES_DIR: Path):
    while True:
        all_notes.clear()
        for file in NOTES_DIR.glob("*.txt"):
            all_notes.append(file.stem)

        print("Your notes:")
        for item in all_notes:
            print(item)
        print()
        print(
            "Select a note from existing ones. or create new - /c ;" \
            " search mode - /s ; quit - /q"
            )
        note_selected = input("you choise?: ").lower()

        if note_selected in all_notes:
            return note_selected
        
        elif note_selected == "/s":
            search_mode()

        elif note_selected == "/c":
            create_note()

        elif note_selected == "/q":
            return note_selected
        
        else:
            print("Not found this note.")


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
            delete_mode()
            break

        elif shoose_mode == "v":
            view_mode()
            break

        elif shoose_mode == "b":
            return
        
        else:
            print("unknow command")
#------------------------------------------------------------
# create functions:
def update_notes_list(notes_list: list):
    for file in NOTES_DIR.glob("*.txt"):
            notes_list.append(file.stem)


def create_note():
    try:
        name = input("Enter name: ")
        with open((NOTES_DIR / (name.lower() + ".txt")), "x", encoding="utf-8") as file:
            title = "/tl "
            text = "/txt "
            title += input("Enter the title note:\n")
            text += input("Enter the text: \n")
            date_now = datetime.now().strftime("%Y-%m-%d")
            #file.write(f"{unique_number()}\n")
            file.write(f"{title}\n")
            file.write(f"{text}\n")
            file.write("/dt " + date_now)
    except FileExistsError: 
        print("Cannot create exissts note")
        input("Press any key to continue")
#--------------------------------------------------------
# main code:
if __name__ == "__main__":
    main()