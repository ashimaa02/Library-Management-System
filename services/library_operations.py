from models.library import Library
from utils.helper import print_line, get_input
import datetime

library = Library()

def show_books():
    print_line()
    print("Available Books:")
    for book, info in library.books.items():
        status = "Available" if info["available"] else "Issued"
        print(f"{book} - {status}")
    print_line()


def issue_book():
    book = get_input("Enter book name: ")
    
    if book in library.books and library.books[book]["available"]:
        student = get_input("Enter student name: ")
        days = int(get_input("Enter duration (days): "))
        
        issue_date = datetime.date.today()
        
        library.books[book]["available"] = False
        library.issued_books[book] = {
            "student": student,
            "issue_date": issue_date,
            "duration": days
        }
        
        print("Book issued successfully!")
    else:
        print("Book not available!")


def return_book():
    book = get_input("Enter book name to return: ")
    
    if book in library.issued_books:
        record = library.issued_books[book]
        
        return_date = datetime.date.today()
        issue_date = record["issue_date"]
        duration = record["duration"]
        
        days_used = (return_date - issue_date).days
        
        fine = 0
        if days_used > duration:
            extra_days = days_used - duration
            weeks = extra_days // 7 + 1
            fine = weeks * 10  # ₹10 per week
        
        library.books[book]["available"] = True
        del library.issued_books[book]
        
        print(f"Book returned! Fine: ₹{fine}")
    else:
        print("This book was not issued!")


def show_issued_books():
    print_line()
    if not library.issued_books:
        print("No books issued.")
    else:
        for book, info in library.issued_books.items():
            print(f"{book} → {info['student']}")
    print_line()