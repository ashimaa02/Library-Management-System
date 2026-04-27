import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from services import library_operations

while True:
    print("\n=== LIBRARY MENU ===")
    print("1. Show Books")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Issued Books")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        library_operations.show_books()
    elif choice == '2':
        library_operations.issue_book()
    elif choice == '3':
        library_operations.return_book()
    elif choice == '4':
        library_operations.show_issued_books()
    elif choice == '5':
        print("Thank you!")
        break
    else:
        print("Invalid choice")