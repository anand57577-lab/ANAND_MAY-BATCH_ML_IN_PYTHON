def add_book(catalog,book_id, title, Author, year):
    catalog[book_id] = [title,Author,year]

def borrow_book(catalog, borrowed_books,book_id):
    if book_id in catalog:
        if book_id not in borrowed_books:
            borrowed_books.append(book_id)
            print("book is successfully borrowed.")
        else:
            print("book is already borrowed.")
    else:
        print("book doesn't exist.")

def return_book(borrowed_books,book_id):
    if book_id in borrowed_books:
        borrowed_books.remove(book_id)
        print("book is returned successfully.")
    else:
        print("book is not borrowed.")

def register_member(members, member_id):
    members.add(member_id)

def show_available(catalog,borrowed_books):
    print("Avalibale Books:")
    for book_id, details in catalog.items():
        if book_id not in borrowed_books:
            title,Author, year = details
            print(f"Book ID : {book_id}, Title : {title} , Author : {Author}, year : {year}")


def main():
    catalog = {} #dic
    borrowed_books = [] #list
    members = set() #set

    add_book(catalog, 101, "The Guide", "R. K. Narayan", 1958)
    add_book(catalog, 102, "Train to Pakistan", "Khushwant Singh", 1956)
    add_book(catalog, 103, "The God of Small Things", "Arundhati Roy", 1997)
    add_book(catalog, 104, "Wings of Fire", "A. P. J. Abdul Kalam", 1999)

    # Registering 3 members (one duplicate)
    register_member(members, 1)
    register_member(members, 2)
    register_member(members, 3)
    register_member(members, 2)   # Duplicate ignored

    print("Registered Members:", members)

    # Borrowing 2 books
    borrow_book(catalog, borrowed_books, 101)
    borrow_book(catalog, borrowed_books, 103)

    # Returning 1 book
    return_book(borrowed_books, 101)

    # Show available books
    show_available(catalog, borrowed_books)

main()