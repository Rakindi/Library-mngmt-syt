from db_config import connect_db
from datetime import date

def add_book():
    conn = connect_db()
    cursor = conn.cursor()

    title = input("Enter book title: ")
    author = input("Enter author: ")
    qty = int(input("Enter quantity: "))

    cursor.execute("INSERT INTO books (title, author, quantity) VALUES (%s,%s,%s)", (title, author, qty))
    conn.commit()

    print("Book added successfully!")

def view_books():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    for row in cursor.fetchall():
        print(row)

def issue_book():
    conn = connect_db()
    cursor = conn.cursor()

    book_id = int(input("Enter book ID: "))
    student_id = int(input("Enter student ID: "))

    cursor.execute("INSERT INTO issued_books (book_id, student_id, issue_date) VALUES (%s,%s,%s)",
                   (book_id, student_id, date.today()))

    cursor.execute("UPDATE books SET quantity = quantity - 1 WHERE id=%s", (book_id,))
    conn.commit()

    print("Book issued!")

def return_book():
    conn = connect_db()
    cursor = conn.cursor()

    issue_id = int(input("Enter issue ID: "))

    cursor.execute("UPDATE issued_books SET return_date=%s WHERE issue_id=%s",
                   (date.today(), issue_id))

    cursor.execute("SELECT book_id, issue_date FROM issued_books WHERE issue_id=%s", (issue_id,))
    book_id, issue_date = cursor.fetchone()

    days = (date.today() - issue_date).days
    fine = max(0, (days - 7) * 5)

    cursor.execute("UPDATE books SET quantity = quantity + 1 WHERE id=%s", (book_id,))
    conn.commit()

    print(f"Returned successfully! Fine: ₹{fine}")

def menu():
    while True:
        print("\n--- Library Menu ---")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_book()
        elif choice == '2':
            view_books()
        elif choice == '3':
            issue_book()
        elif choice == '4':
            return_book()
        elif choice == '5':
            break
        else:
            print("Invalid choice!")

menu()