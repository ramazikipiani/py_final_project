import os

BOOKS_FILE = "books.txt"


class LibraryItem:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def get_display_info(self):
        return self.title + " - " + self.author


class Book(LibraryItem):
    def __init__(self, title, author, year):
        super().__init__(title, author)
        self.year = year

    def get_display_info(self):
        base_info = super().get_display_info()
        return base_info + " (" + str(self.year) + ")"


class BookManager:
    def __init__(self):
        self.books = []
        self.load_from_file()

    def load_from_file(self):
        self.books = []
        if not os.path.exists(BOOKS_FILE):
            return
        with open(BOOKS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split("|", 2)
                if len(parts) == 3:
                    title, author, year = parts
                    self.books.append(Book(title, author, int(year)))

    def save_to_file(self):
        with open(BOOKS_FILE, "w", encoding="utf-8") as f:
            for book in self.books:
                f.write(book.title + "|" + book.author + "|" + str(book.year) + "\n")

    def add_book(self, title, author, year):
        new_book = Book(title, author, year)
        self.books.append(new_book)
        self.save_to_file()

    def show_all_books(self):
        if len(self.books) == 0:
            print("წიგნების სია ცარიელია.")
            return
        print("\n--- ყველა წიგნი ---")
        for index in range(len(self.books)):
            print(str(index + 1) + ". " + self.books[index].get_display_info())

    def search_by_title(self, title):
        results = []
        search_text = title.strip().lower()
        for book in self.books:
            if search_text in book.title.lower():
                results.append(book)
        return results

    def delete_book(self, title):
        for book in self.books:
            if book.title.strip().lower() == title.strip().lower():
                self.books.remove(book)
                self.save_to_file()
                return True
        return False


def get_valid_text(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value == "":
            print("ველი არ შეიძლება იყოს ცარიელი, სცადეთ თავიდან.")
            continue
        if "|" in value:
            print("სიმბოლო '|' დაუშვებელია, სცადეთ თავიდან.")
            continue
        return value


def get_valid_year(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value.isdigit() and 1400 <= int(value) <= 2100:
            return int(value)
        print("გთხოვთ შეიყვანოთ ვალიდური წელი (მაგ: 2020).")


def print_menu():
    print("\n=== წიგნების მართვის სისტემა ===")
    print("1. წიგნის დამატება")
    print("2. ყველა წიგნის ნახვა")
    print("3. წიგნის ძებნა სათაურით")
    print("4. წიგნის წაშლა")
    print("5. გასვლა")


def run_library():
    manager = BookManager()

    while True:
        print_menu()
        choice = input("აირჩიეთ მოქმედება (1-5): ").strip()

        if choice == "1":
            title = get_valid_text("სათაური: ")
            author = get_valid_text("ავტორი: ")
            year = get_valid_year("გამოცემის წელი: ")
            manager.add_book(title, author, year)
            print("წიგნი წარმატებით დაემატა.")

        elif choice == "2":
            manager.show_all_books()

        elif choice == "3":
            title = get_valid_text("შეიყვანეთ საძიებო სათაური: ")
            results = manager.search_by_title(title)
            if len(results) == 0:
                print("წიგნი ვერ მოიძებნა.")
            else:
                print("\n--- ნაპოვნი წიგნები ---")
                for book in results:
                    print(book.get_display_info())

        elif choice == "4":
            title = get_valid_text("შეიყვანეთ წასაშლელი წიგნის სათაური: ")
            deleted = manager.delete_book(title)
            if deleted:
                print("წიგნი წაიშალა.")
            else:
                print("წიგნი ვერ მოიძებნა.")

        elif choice == "5":
            print("პროგრამა დასრულდა.")
            break

        else:
            print("არასწორი არჩევანი, სცადეთ თავიდან.")


if __name__ == "__main__":
    run_library()
