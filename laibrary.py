from datetime import datetime, timedelta

class Library:
    def __init__(self):
        self.books = [
            {'id': 101, 'title': 'Python Basics', 'author': 'John Doe', 'category': 'Programming', 'total_copies': 4, 'available_copies': 4},
            {'id': 102, 'title': 'The Silent River', 'author': 'L. Walker', 'category': 'Fiction', 'total_copies': 3, 'available_copies': 2},
            {'id': 103, 'title': 'Learn C++', 'author': 'M. Allen', 'category': 'Technology', 'total_copies': 2, 'available_copies': 0}
        ]
        self.members = [
            {'id': 1, 'name': 'Ali Khan'},
            {'id': 2, 'name': 'Sara Malik'}
        ]
        self.transactions = []
        self.next_book_id = 104
        self.next_member_id = 3
        self.due_days = 7

    # 1. Show all books
    def show_all_books(self):
        print("\n--- All Books ---")
        if not self.books:
            print("No books found.")
            return
        print(f"{'ID':<5}{'Title':<25}{'Author':<20}{'Category':<15}{'Available':<10}")
        print("="*70)
        for b in self.books:
            print(f"{b['id']:<5}{b['title']:<25}{b['author']:<20}{b['category']:<15}{b['available_copies']:<10}")

    # 2. Show only available books
    def show_available_books(self):
        print("\n--- Available Books ---")
        available_books = [b for b in self.books if b['available_copies'] > 0]
        if not available_books:
            print("No books available right now.")
            return
        print(f"{'ID':<5}{'Title':<25}{'Author':<20}{'Category':<15}{'Available':<10}")
        print("="*70)
        for b in available_books:
            print(f"{b['id']:<5}{b['title']:<25}{b['author']:<20}{b['category']:<15}{b['available_copies']:<10}")

    # 3. Show all members
    def show_members(self):
        print("\n--- Members ---")
        if not self.members:
            print("No members registered yet.")
            return
        print(f"{'ID':<5}{'Name':<25}")
        print("="*30)
        for m in self.members:
            print(f"{m['id']:<5}{m['name']:<25}")

    # 4. Search book by title/author/category
    def search_book(self):
        query = input("Enter title, author or category: ").strip().lower()
        result = [b for b in self.books if query in b['title'].lower() or query in b['author'].lower() or query in b['category'].lower()]
        print(f"\n--- Search Results for '{query}' ---")
        if not result:
            print("No book found.")
            return
        print(f"{'ID':<5}{'Title':<25}{'Author':<20}{'Category':<15}{'Available':<10}")
        print("="*70)
        for b in result:
            print(f"{b['id']:<5}{b['title']:<25}{b['author']:<20}{b['category']:<15}{b['available_copies']:<10}")

    # 5. Borrow a book
    def borrow_book(self):
        try:
            book_id = int(input("Enter book ID: "))
            member_id = int(input("Enter your member ID: "))
        except ValueError:
            print("Invalid input.")
            return
        book = next((b for b in self.books if b['id'] == book_id), None)
        member = next((m for m in self.members if m['id'] == member_id), None)
        if not book or not member:
            print("Book or member not found.")
            return
        if book['available_copies'] == 0:
            print("No copies available.")
            return
        book['available_copies'] -= 1
        borrow_date = datetime.now()
        due_date = borrow_date + timedelta(days=self.due_days)
        self.transactions.append({
            'member_id': member_id,
            'book_id': book_id,
            'borrow_date': borrow_date,
            'due_date': due_date
        })
        print(f"{member['name']} borrowed '{book['title']}'. Return by {due_date.strftime('%Y-%m-%d')}.")

    # 6. Return a book
    def return_book(self):
        try:
            book_id = int(input("Enter book ID: "))
            member_id = int(input("Enter member ID: "))
        except ValueError:
            print("Invalid input.")
            return
        trans = next((t for t in self.transactions if t['book_id'] == book_id and t['member_id'] == member_id), None)
        if not trans:
            print("No record found.")
            return
        self.transactions.remove(trans)
        book = next(b for b in self.books if b['id'] == book_id)
        book['available_copies'] += 1
        print("Book returned successfully.")

    # 7. View books borrowed by a member
    def member_books(self):
        try:
            member_id = int(input("Enter member ID: "))
        except ValueError:
            print("Invalid input.")
            return
        member = next((m for m in self.members if m['id'] == member_id), None)
        if not member:
            print("Member not found.")
            return
        user_trans = [t for t in self.transactions if t['member_id'] == member_id]
        print(f"\nBooks borrowed by {member['name']}:")
        if not user_trans:
            print("No books borrowed.")
            return
        print(f"{'Book ID':<10}{'Title':<25}{'Due Date':<15}{'Status':<10}")
        print("="*60)
        for t in user_trans:
            book = next(b for b in self.books if b['id'] == t['book_id'])
            status = "Overdue" if datetime.now() > t['due_date'] else "On time"
            print(f"{t['book_id']:<10}{book['title']:<25}{t['due_date'].strftime('%Y-%m-%d'):<15}{status:<10}")

    # 8. Add a new book
    def add_book(self):
        title = input("Title: ")
        author = input("Author: ")
        category = input("Category: ")
        try:
            copies = int(input("Copies: "))
        except ValueError:
            print("Invalid number.")
            return
        new_book = {'id': self.next_book_id, 'title': title, 'author': author, 'category': category,
                    'total_copies': copies, 'available_copies': copies}
        self.books.append(new_book)
        self.next_book_id += 1
        print(f"Book '{title}' added successfully.")

    # 9. Add a new member
    def add_member(self):
        name = input("Enter member name: ")
        new_member = {'id': self.next_member_id, 'name': name}
        self.members.append(new_member)
        self.next_member_id += 1
        print(f"Member '{name}' added successfully.")

    # 10. Update book info
    def update_book(self):
        try:
            book_id = int(input("Enter book ID to update: "))
        except ValueError:
            print("Invalid input.")
            return
        book = next((b for b in self.books if b['id'] == book_id), None)
        if not book:
            print("Book not found.")
            return
        print("Leave blank to keep current value.")
        title = input(f"Title ({book['title']}): ") or book['title']
        author = input(f"Author ({book['author']}): ") or book['author']
        category = input(f"Category ({book['category']}): ") or book['category']
        try:
            total_copies = input(f"Total Copies ({book['total_copies']}): ")
            total_copies = int(total_copies) if total_copies else book['total_copies']
        except ValueError:
            print("Invalid number. Keeping old value.")
            total_copies = book['total_copies']
        book.update({'title': title, 'author': author, 'category': category, 'total_copies': total_copies})
        book['available_copies'] = min(book['available_copies'], total_copies)
        print("Book updated successfully.")

    # 11. Update member info
    def update_member(self):
        try:
            member_id = int(input("Enter member ID to update: "))
        except ValueError:
            print("Invalid input.")
            return
        member = next((m for m in self.members if m['id'] == member_id), None)
        if not member:
            print("Member not found.")
            return
        name = input(f"Name ({member['name']}): ") or member['name']
        member['name'] = name
        print("Member updated successfully.")

    # 12. Show overdue books
    def overdue_books(self):
        overdue = [t for t in self.transactions if datetime.now() > t['due_date']]
        if not overdue:
            print("No overdue books.")
            return
        print(f"\n{'Book ID':<10}{'Member ID':<10}{'Title':<25}{'Due Date':<15}")
        print("="*60)
        for t in overdue:
            book = next(b for b in self.books if b['id'] == t['book_id'])
            print(f"{t['book_id']:<10}{t['member_id']:<10}{book['title']:<25}{t['due_date'].strftime('%Y-%m-%d'):<15}")

# ==================== Menu & Main Loop ====================
def menu():
    print("\n==== LIBRARY MENU ====")
    print("1. Show All Books")
    print("2. Show Available Books")
    print("3. Show Members")
    print("4. Search Book")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. View Member Borrowed Books")
    print("8. Add Book")
    print("9. Add Member")
    print("10. Update Book")
    print("11. Update Member")
    print("12. Show Overdue Books")
    print("0. Exit")

def main():
    lib = Library()
    while True:
        menu()
        choice = input("Enter your choice: ").strip()
        if choice == '1':
            lib.show_all_books()
        elif choice == '2':
            lib.show_available_books()
        elif choice == '3':
            lib.show_members()
        elif choice == '4':
            lib.search_book()
        elif choice == '5':
            lib.borrow_book()
        elif choice == '6':
            lib.return_book()
        elif choice == '7':
            lib.member_books()
        elif choice == '8':
            lib.add_book()
        elif choice == '9':
            lib.add_member()
        elif choice == '10':
            lib.update_book()
        elif choice == '11':
            lib.update_member()
        elif choice == '12':
            lib.overdue_books()
        elif choice == '0':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
