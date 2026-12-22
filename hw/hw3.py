class LibraryBook:
    def __init__(self, book_id, title, author):
        self.book_id=book_id
        self.title=title
        self.author=author
        self.is_available=True
    def borrow(self):
        if self.is_available:
            self.is_available=False
            print("Kitob band qilindi")
        else:
            print("Kitob allaqachon band!")
    def return_book(self):
        self.is_available=True
        print("Kitob qaytarildi")
    def get_info(self):
        holat="Mavjud" if self.is_available else "Band"
        return f"""Kitob: '{self.title}' | Muallif: {self.author} | Xolat: {holat}"""

kitob = LibraryBook(book_id=101, title="Sariq devni minib", author="Xudoyberdi To‘xtaboyev")
kitob.borrow()
kitob.return_book()
print(kitob.get_info())