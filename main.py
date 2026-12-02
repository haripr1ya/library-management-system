
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="hari@123",
    database="my_library"
)

cur = con.cursor()

print("MySQL Connected Successfully!")

 
while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Insert Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Insert Book")

    elif choice == 2:
        print("Display Books")

    elif choice == 3:
        print("Search Book")

    elif choice == 4:
        print("Update Book")

    elif choice == 5:
        print("Delete Book")

    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

    if choice == 1:
        print("\n--- INSERT BOOK ---")

        book_name = input("Enter book name: ")
        author = input("Enter author name: ")
        price = float(input("Enter book price: "))

        sql = "INSERT INTO books (book_name, author, price) VALUES (%s, %s, %s)"
        values = (book_name, author, price)

        cur.execute(sql, values)
        con.commit()

        print("Book inserted successfully!")

  
    elif choice == 2:
        print("\n--- DISPLAY BOOKS ---")

        cur.execute("SELECT * FROM books")

        result = cur.fetchall()

        if result:
            for book in result:
                print("Book ID:", book[0])
                print("Book Name:", book[1])
                print("Author:", book[2])
                print("Price:", book[3])
                print("----------------------")
        else:
            print("No books found!")


    elif choice == 3:
        print("\n--- SEARCH BOOK ---")

        book_id = int(input("Enter Book ID: "))

        sql = "SELECT * FROM books WHERE book_id = %s"
        value = (book_id,)

        cur.execute(sql, value)

        result = cur.fetchone()

        if result:
            print("Book ID:", result[0])
            print("Book Name:", result[1])
            print("Author:", result[2])
            print("Price:", result[3])
        else:
            print("Book not found!")


    elif choice == 4:
        print("\n--- UPDATE BOOK ---")

        book_id = int(input("Enter Book ID to update: "))

        cur.execute("SELECT * FROM books WHERE book_id = %s", (book_id,))
        result = cur.fetchone()

        if result:
            book_name = input("Enter new book name: ")
            author = input("Enter new author name: ")
            price = float(input("Enter new price: "))

            sql = """UPDATE books
                     SET book_name = %s, author = %s, price = %s
                     WHERE book_id = %s"""

            values = (book_name, author, price, book_id)

            cur.execute(sql, values)
            con.commit()

            print("Book updated successfully!")
        else:
            print("Book not found!")

    elif choice == 5:
        print("\n--- DELETE BOOK ---")

        book_id = int(input("Enter Book ID to delete: "))

        cur.execute("SELECT * FROM books WHERE book_id = %s", (book_id,))
        result = cur.fetchone()

        if result:
            sql = "DELETE FROM books WHERE book_id = %s"
            cur.execute(sql, (book_id,))
            con.commit()

            print("Book deleted successfully!")
        else:
            print("Book not found!")
cur.close()
con.close()

print("Database connection closed!")

