import sys

# Custom Exception Classes from Flowchart 3
class BookNotFoundError(Exception):
    pass

class MemberNotFoundError(Exception):
    pass

class BookUnavailableError(Exception):
    pass


class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True  # Flowchart 1: with available = True

    def borrow(self):
        self.available = False  # Flowchart 3: sets available = False


class Member:
    def __init__(self, member_id, name, email):
        self.member_id = member_id
        self.name = name
        self.email = email


class Loan:
    def __init__(self, loan_id, book, member):
        self.loan_id = loan_id
        self.book = book
        self.member = member
        self.is_active = True  # Flowchart 7: checked via loan.is_active


class LibraryService:
    def __init__(self):
        # Flowchart storage mechanisms
        self._books = {}     # Key: book.book_id (Flowchart 1)
        self._members = {}   # Key: member.member_id (Flowchart 2)
        self._loans = []     # Append to _loans list (Flowchart 3)
        self._loan_counter = 1

    # 1. Add Book Flowchart
    def add_book(self):
        book_id = input("Input: Book ID: ").strip()
        title = input("Input: Book Title: ").strip()
        author = input("Input: Book Author: ").strip()
        
        # Create Book and store in dictionary
        book = Book(book_id, title, author)
        self._books[book.book_id] = book
        
        print(f'Output: "Book added: {title}"')

    # 2. Register Member Flowchart
    def register_member(self):
        member_id = input("Input: Member ID: ").strip()
        name = input("Input: Member Name: ").strip()
        email = input("Input: Member Email: ").strip()
        
        # Create Member object and store in dictionary
        member = Member(member_id, name, email)
        self._members[member.member_id] = member
        
        print(f'Output: "Member registered: {name}"')

    # 3. Borrow Book Flowchart
    def borrow_book(self):
        book_id = input("Input: Book ID: ").strip()
        member_id = input("Input: Member ID: ").strip()

        try:
            # Step 1: book = _books.get(book_id)
            book = self._books.get(book_id)
            if book is None:
                raise BookNotFoundError("Book not found.")

            # Step 2: member = _members.get(member_id)
            member = self._members.get(member_id)
            if member is None:
                raise MemberNotFoundError("Member not found.")

            # Step 3: book.available is False?
            if book.available is False:
                raise BookUnavailableError("Book is already borrowed.")

            # Step 4: Success path logic
            loan_id = f"L{self._loan_counter:03d}"  # Generate loan_id "L{n:03d}"
            self._loan_counter += 1
            
            new_loan = Loan(loan_id, book, member)
            self._loans.append(new_loan)
            
            book.borrow()  # Calls book.borrow() block from flowchart

            print(f'Output: "{member.name} borrowed {book.title}"')

        except (BookNotFoundError, MemberNotFoundError, BookUnavailableError) as error:
            # Flowchart: Output: error message
            print(f'Output: {error}')

    # 4. Return Book Flowchart
    def return_book(self):
        # Even though your image 4 duplicated the borrow visual, 
        # a logical system inverse needs a clean return mechanism:
        book_id = input("Input: Book ID to return: ").strip()
        book = self._books.get(book_id)
        
        if book is None:
            print("Output: Book not found.")
            return

        if book.available:
            print("Output: Book is already available in the library.")
            return

        # Locate active loan and close it out
        for loan in self._loans:
            if loan.book.book_id == book_id and loan.is_active:
                loan.is_active = False
                book.available = True
                print(f'Output: "Book added back: {book.title}"')
                return

    # 5. View Books Flowchart
    def view_books(self):
        # books = service.view_books() -> list(_books.values())
        books = list(self._books.values())
        
        if not books:  # books is empty? -> YES
            print('Output: "No books found."')
            return

        # books is empty? -> NO
        print('Output: "Books:" header')
        for book in books:
            if book.available is True:
                status = "Available"
            else:
                status = "Borrowed"
            
            # Print structure template matching exact flowchart layout rules
            print(f'Output: "{book.book_id} - {book.title} by {book.author} [{status}]"')

    # 6. View Members Flowchart
    def view_members(self):
        # members = service.view_members() -> list(_members.values())
        members = list(self._members.values())
        
        if not members:  # members is empty? -> YES
            print('Output: "No members found."')
            return

        # members is empty? -> NO
        print('Output: "Members:" header')
        for member in members:
            print(f'Output: "{member.member_id} - {member.name} ({member.email})"')

    # 7. View Loans Flowchart
    def view_loans(self):
        # loans = service.view_loans() -> list(_loans)
        loans = list(self._loans)
        
        if not loans:  # loans is empty? -> YES
            print('Output: "No loans found."')
            return

        # loans is empty? -> NO
        print('Output: "Loans:" header')
        for loan in loans:
            if loan.is_active is True:
                status = "Active"
            else:
                status = "Closed"
            
            print(f'Output: "{loan.loan_id} - {loan.member.name} borrowed {loan.book.title} [{status}]"')


# Central control execution wrapper matching the main.py structure patterns
def main():
    service = LibraryService()

    while True:
        # Flowchart interaction wrapper pattern
        choice = input("Display menu and read user choice = ").strip()

        if choice == "1":
            service.add_book()
        elif choice == "2":
            service.register_member()
        elif choice == "3":
            service.borrow_book()
        elif choice == "4":
            service.return_book()
        elif choice == "5":
            service.view_books()
        elif choice == "6":
            service.view_members()
        elif choice == "7":
            service.view_loans()
        elif choice == "8":
            # 8. Exit Flowchart steps completely mapped out
            print('Output: "Program closed."')
            print("Execute break statement")
            print("Program execution ends (returns to operating system)")
            break
        else:
            pass

if __name__ == "__main__":
    main()