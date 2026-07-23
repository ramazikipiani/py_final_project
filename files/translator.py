import os

DICTIONARY_FILE = "dictionary.txt"
LANGUAGES = ["ქართული", "ინგლისური", "რუსული"]
LANG_INDEX = {"ქართული": 0, "ინგლისური": 1, "რუსული": 2}


def load_dictionary():
    entries = []
    if not os.path.exists(DICTIONARY_FILE):
        return entries
    with open(DICTIONARY_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            parts = line.split("=")
            if len(parts) == 3:
                entries.append(parts)
    return entries


def save_new_entry(georgian, english, russian):
    with open(DICTIONARY_FILE, "a", encoding="utf-8") as f:
        f.write(georgian + "=" + english + "=" + russian + "\n")


def choose_language(prompt_text):
    while True:
        print(prompt_text)
        for i in range(len(LANGUAGES)):
            print(str(i + 1) + ". " + LANGUAGES[i])
        choice = input("აირჩიეთ (1-3): ").strip()
        if choice in ["1", "2", "3"]:
            return LANGUAGES[int(choice) - 1]
        print("არასწორი არჩევანი, სცადეთ თავიდან.\n")


def translate_word(word, from_lang, to_lang, entries):
    from_i = LANG_INDEX[from_lang]
    to_i = LANG_INDEX[to_lang]
    word_lower = word.strip().lower()
    for entry in entries:
        if entry[from_i].strip().lower() == word_lower:
            return entry[to_i]
    return None


def add_missing_word(word, from_lang, to_lang):
    print("სიტყვა ლექსიკონში ვერ მოიძებნა.")
    add_choice = input("გსურთ დაამატოთ ეს სიტყვა ლექსიკონში? (დიახ/არა): ").strip().lower()
    if add_choice not in ["დიახ", "yes", "y", "დ"]:
        print("სიტყვა არ დაემატა.\n")
        return

    translations = {}
    translations[from_lang] = word.strip()

    for lang in LANGUAGES:
        if lang == from_lang:
            continue
        value = input("შეიყვანეთ თარგმანი (" + lang + "): ").strip()
        translations[lang] = value

    georgian = translations["ქართული"]
    english = translations["ინგლისური"]
    russian = translations["რუსული"]

    if georgian == "" or english == "" or russian == "":
        print("ცარიელი მნიშვნელობები დაუშვებელია, სიტყვა არ დაემატა.\n")
        return

    save_new_entry(georgian, english, russian)
    print("სიტყვა წარმატებით დაემატა ლექსიკონში.\n")


def run_translator():
    print("=== თარჯიმანი ===\n")

    while True:
        from_lang = choose_language("\nსაწყისი ენა:")
        to_lang = choose_language("სამიზნე ენა:")

        if from_lang == to_lang:
            print("საწყისი და სამიზნე ენა არ შეიძლება ერთი და იგივე იყოს.\n")
            continue

        while True:
            word = input("\nშეიყვანეთ სიტყვა ან ფრაზა (" + from_lang + "), ან 'exit' გასასვლელად: ").strip()
            if word.lower() == "exit":
                return
            if word == "":
                print("სიტყვა არ შეიძლება იყოს ცარიელი.")
                continue

            entries = load_dictionary()
            result = translate_word(word, from_lang, to_lang, entries)

            if result is not None:
                print("თარგმანი (" + to_lang + "): " + result)
            else:
                add_missing_word(word, from_lang, to_lang)

            again = input("გსურთ კიდევ ერთი თარგმანი? (დიახ/არა): ").strip().lower()
            if again not in ["დიახ", "yes", "y", "დ"]:
                return


if __name__ == "__main__":
    run_translator()
