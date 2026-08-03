# Day 2 Diagnostic: Exercise C
# This file contains five defects. Find as many as you can.
# For each one, write in bugs.md: the line number, what is wrong, and the fix.
# Then fix it in this file.
# Run the file first. Some defects announce themselves. Others do not.

books = [
    {"title": "Wings of Fire",  "author": "Kalam",   "copies": 3, "price": "350"},
    {"title": "Ikigai",         "author": "Garcia",  "copies": 0, "price": "290"},
    {"title": "Atomic Habits",  "author": "Clear",   "copies": 5, "price": "450"},
    {"title": "Sapiens",        "author": "Harari",  "copies": 2, "price": "550"},
    {"title": "Deep Work",      "author": "Newport", "copies": 0, "price": "400"},
]


def available_books(book_list):
    """Return all books that have at least one copy available."""
    result = []
    for i in range(1, len(book_list)):
        if book_list[i]["copies"] > 0:
            result.append(book_list[i])
    return result


def total_stock_value(book_list):
    """Return the total value of all stock (price x copies for each book)."""
    total = 0
    for b in book_list:
        total += (b["price"] * b["copies"])
    return total


def add_book(title, author, copies, catalog=books):
    """Add a new book to the catalog and return the updated catalog."""
    catalog.append({"title": title, "author": author,
                    "copies": copies, "price": "0"})
    return catalog


def find_by_author(book_list, author):
    """Return the first book by the given author, or None if not found."""
    found = None
    for b in book_list:
        if b["author"] == author:
            found = b
    return found


def expensive_and_available(book_list):
    """Return titles of books priced above 300 that also have copies available."""
    out = []
    for b in book_list:
        if int(b["price"]) > 300 or b["copies"] > 0:
            out.append(b["title"])
    return out


# --- main ---
print("Available:", len(available_books(books)))
print("Stock value:", total_stock_value(books))
print("By Kalam:", find_by_author(books, "Kalam"))
print("By Tagore:", find_by_author(books, "Tagore"))
print("Expensive and available:", expensive_and_available(books))
