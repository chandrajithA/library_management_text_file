import os

FILE_NAME = "books.txt"


def load_books():
    """Load books from text file into a dictionary."""
    books = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            for line in f:
                title, author, status = line.strip().split("|")
                books[title.lower()] = {
                    "title": title,
                    "author": author,
                    "available": status
                }
    return books


def save_books(books):
    """Save all books back to text file."""
    with open(FILE_NAME, "w") as f:
        for b in books.values():
            f.write(f"{b['title']}|{b['author']}|{b['available']}\n")


def add_book(books):
    title = input("Enter book title: ").strip()
    if title.lower() in books:
        print("Book with this title already exists.")
        return

    author = input("Enter author name: ").strip()

    books[title.lower()] = {
        "title": title,
        "author": author,
        "available": "yes"
    }

    save_books(books)
    print("Book added successfully.")


def borrow_book(books):
    title = input("Enter book title to borrow: ").strip().lower()

    if title not in books:
        print("Book not found.")
        return

    if books[title]["available"] == "no":
        print("Book is already borrowed.")
        return

    books[title]["available"] = "no"
    save_books(books)
    print("Book borrowed successfully.")


def return_book(books):
    title = input("Enter book title to return: ").strip().lower()

    if title not in books:
        print("Book not found in library.")
        return

    if books[title]["available"] == "yes":
        print("This book was not borrowed.")
        return

    books[title]["available"] = "yes"
    save_books(books)
    print("Book returned successfully.")


def display_books(books):
    print("\nAvailable Books:")
    for b in books.values():
        if b["available"] == "yes":
            print(f"{b['title']} by {b['author']}")

    print("\nBorrowed Books:")
    for b in books.values():
        if b["available"] == "no":
            print(f"{b['title']} by {b['author']}")
    print()


def main():
    books = load_books()

    while True:
        print("\nLibrary Management System")
        print("1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Display Books")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_book(books)
        elif choice == "2":
            borrow_book(books)
        elif choice == "3":
            return_book(books)
        elif choice == "4":
            display_books(books)
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
