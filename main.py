class Book:
    def __init__(self, title, author, pages, code):
        self.title = title
        self.author = author
        self._pages = pages
        self.__code = code
        self.current = 0
        self.mark = 0

    def read(self, pages):
        self.current += pages

    def bookmark(self, page):
        self.mark = page

    def info(self):
        print(f"Reading {self.current} pages")
        print(f"Bookmark at {self.mark}")


bk = Book("Python", "Ali", 200, "X1")
bk.read(10)
bk.bookmark(50)
bk.info()
