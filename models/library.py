class Library:
    def __init__(self):
        self.books = {
            "Python": {"available": True},
            "Maths": {"available": True},
            "Physics": {"available": True}
        }
        self.issued_books = {}