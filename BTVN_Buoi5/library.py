class Book:
    def __init__(self, title, author, is_borrowed=False):
        self.title = title
        self.author = author
        self._is_borrowed = is_borrowed

    @property
    def is_borrowed(self):
        return self._is_borrowed

    def borrow(self):
        if not self._is_borrowed:
            self._is_borrowed = True
            return True
        return False

    def give_back(self):
        if self._is_borrowed:
            self._is_borrowed = False
            return True
        return False

    def describe(self):
        status = "Đang được mượn" if self._is_borrowed else "Chưa được mượn"
        return f"Sách: '{self.title}' - Tác giả: {self.author} | Trạng thái: {status}"

book1 = Book("Python cơ bản", "Linh")
book2 = Book("Git thực hành", "Hà")

print(book1.describe())
print(book2.describe())

print("Mượn book1 lần 1:", book1.borrow())      
print("Mượn book1 lần 2:", book1.borrow())   
print("Trạng thái is_borrowed của book1:", book1.is_borrowed)
print(book1.describe())

print("Trả book1 lần 1:", book1.give_back())   
print("Trả book1 lần 2:", book1.give_back())    
print("Trả book2 (chưa mượn):", book2.give_back()) 
print(book1.describe())
print(book2.describe())