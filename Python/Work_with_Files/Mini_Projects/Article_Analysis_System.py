import string
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
FILE_DIR = BASE_DIR / "files"
file_path = FILE_DIR / "note.txt" 

def text_to_words(text: str):
    table = str.maketrans(string.punctuation, " " * len(string.punctuation))
    new_text = text.translate(table)
    words_list = new_text.split()
    words = []

    for item in words_list:
        item = item.strip()
        words.append(item.lower())
    
    return words


def find_most_frequently_word(dictionary: dict):
    most_rep_word = ""
    amount_of_repeats = 0

    for word,count in dictionary.items():
        if  count > amount_of_repeats:
            most_rep_word = word
            amount_of_repeats = count
    
    return most_rep_word, amount_of_repeats


try:
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()
        lines = text.splitlines()

    words = text_to_words(text)
    largest_word = ""
    words_count = {}

    for word in words:
        if word in words_count:
            words_count[word] += 1
            continue

        words_count[word] = 1
        if len(largest_word) < len(word):
            largest_word = word   

    most_rep_word,amount_of_repeats = find_most_frequently_word(words_count)
                                                            
    print(f"Amount of lines: {len(lines)}")
    print(f"Amount of words: {len(words)}, different words: {len(words_count)}")
    print(f"Amount with software symbols: {len(text)}")
    print(f"Largest word: {largest_word}")
    print(f"The most repeat word: {most_rep_word}, {amount_of_repeats} times")

    report = FILE_DIR / "report.txt"
    with open(report, "w", encoding="utf8") as file:
        file.write(f"Amount of lines: {len(lines)}\n")
        file.write(
            f"Amount of words: {len(words)}, "
            f"different words: {len(words_count)}\n"
            )
        file.write(f"Amount with software symbols: {len(text)}\n")
        file.write(f"Largest word: {largest_word}\n")
        file.write(
            f"The most repeat word: {most_rep_word}, "
            f"{amount_of_repeats} times\n"
            )
        time_analyse = datetime.now().strftime("%Y-%m-%d %H:%M")
        file.write(f"\nTime processing: {time_analyse}\n")
except FileNotFoundError:
    print("File doesn't exist")