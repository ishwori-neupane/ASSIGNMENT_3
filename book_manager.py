# Exercise3： Simple Book Management System
# Objective: Write a program to help users manage their personal book collection. The program should
# allow the user to add, remove, and search for books.
# Requirements :
books={}
print("For adding a book, use the format: ADD title, author")
print("For removing a book, use the format: REMOVE title")
print("For searching a book, use the format: SEARCH title")

input_command=input("Enter a command (ADD, Remove, Search) followed by the book title and author: ")
if input_command.startswith("ADD "):

    parts = input_command[4:].split(", ", 1)
    
    if len(parts) == 2:
        title = parts[0]
        author = parts[1]

        if title   in books:
            print(f"The book '{title }' already exists in the collection.")
        else:
            books[title] = author
            print(f"Book added: '{title }' by {author}")

    else:
        print("Invalid input. Please use ADD title, author.")

elif input_command.startswith("REMOVE "):
    title = input_command[7:]

    if title in books:
        del books[title]
        print(f"Book removed: '{title}'")
    else:
        print(f"Book not found: '{title}'")

elif input_command.startswith("SEARCH "):
    title = input_command[7:]

    if title in books:
        author = books[title]
        print(f"Book found: '{title}' by {author}")
    else:
        print(f"Book not found: '{title}'")
else:
    print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")

# •Book List: The program should maintain a list of books, where each book is represented by a dictionary
# containing the book's title and author.
# •Adding Books: When adding a book, the program should check to see if the book already exists in the
# collection.
# •Removing Books: When removing a book, the program should verify that the book is in the list.
# •Searching for Books: When searching for a book, if found, the program should display "Book found:
# title by author". If the book is not found, it should display "Book not found".
# •Error Handling: If the user enters an incorrect command format, the program should prompt them with
# "Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author."