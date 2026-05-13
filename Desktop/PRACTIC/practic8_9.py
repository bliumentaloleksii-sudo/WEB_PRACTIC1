class LibraryItem:
    """Базовий клас для всіх елементів бібліотеки."""
    def __init__(self, item_id, title):
        self.item_id = item_id
        self.title = title
        self.is_borrowed = False

    def borrow_item(self):
        """Логіка видачі елемента."""
        if not self.is_borrowed:
            self.is_borrowed = True
            return True
        else:
            print(f"[-] Помилка: '{self.title}' вже знаходиться на руках.")
            return False

    def return_item(self):
        """Логіка повернення елемента."""
        if self.is_borrowed:
            self.is_borrowed = False
            return True
        else:
            print(f"[-] Помилка: '{self.title}' наразі не виданий.")
            return False

    def display_info(self):
        """Виводить базову інформацію про елемент."""
        status = "Видано" if self.is_borrowed else "В наявності"
        print(f"ID: {self.item_id} | Назва: '{self.title}' | Статус: {status}")


class Book(LibraryItem):
    """Похідний клас для книг."""
    def __init__(self, item_id, title, author):
        super().__init__(item_id, title)
        self.author = author

    def display_info(self):
        """Перевизначений метод виводу для книги (Поліморфізм)."""
        status = "Видано" if self.is_borrowed else "В наявності"
        print(f"[Книга] ID: {self.item_id} | Назва: '{self.title}' | Автор: {self.author} | Статус: {status}")


class Magazine(LibraryItem):
    """Похідний клас для журналів."""
    def __init__(self, item_id, title, issue_number, publication_date):
        super().__init__(item_id, title)
        self.issue_number = issue_number
        self.publication_date = publication_date

    def display_info(self):
        """Перевизначений метод виводу для журналу (Поліморфізм)."""
        status = "Видано" if self.is_borrowed else "В наявності"
        print(f"[Журнал] ID: {self.item_id} | Назва: '{self.title}' | Випуск: №{self.issue_number} ({self.publication_date}) | Статус: {status}")


class Reader:
    """Клас, що представляє читача бібліотеки."""
    def __init__(self, reader_id, name):
        self.reader_id = reader_id
        self.name = name
        self.borrowed_items = []

    def borrow_item(self, item):
        """Читач бере елемент бібліотеки."""
        print(f"\nДія: {self.name} намагається взяти '{item.title}'")
        if item.borrow_item():
            self.borrowed_items.append(item)
            print(f"[+] Успіх: {self.name} отримав '{item.title}'.")

    def return_item(self, item):
        """Читач повертає елемент бібліотеки."""
        print(f"\nДія: {self.name} намагається повернути '{item.title}'")
        if item in self.borrowed_items:
            item.return_item()
            self.borrowed_items.remove(item)
            print(f"[+] Успіх: {self.name} повернув '{item.title}'.")
        else:
            print(f"[-] Помилка: {self.name} не позичав цей елемент.")

    def display_info(self):
        """Виводить інформацію про читача та його позичені книги/журнали."""
        print(f"\nІнформація про читача:")
        print(f"Ім'я: {self.name} (ID: {self.reader_id})")
        
        if not self.borrowed_items:
            print("Позичені матеріали: відсутні.")
        else:
            print("Позичені матеріали:")
            for item in self.borrowed_items:
                print("  -> ", end="")
                item.display_info()
        print("")


# БЛОК ТЕСТУВАННЯ
if __name__ == "__main__":
    book1 = Book(item_id="B001", title="Основи програмування на Python", author="Джон Сміт")
    book2 = Book(item_id="B002", title="Алгоритми та структури даних", author="Томас Кормен")
    mag1 = Magazine(item_id="M001", title="Science Today", issue_number=42, publication_date="Травень 2026")

    reader1 = Reader(reader_id="R100", name="Олексій")
    reader2 = Reader(reader_id="R101", name="Марія")

    reader1.borrow_item(book1)
    reader1.borrow_item(mag1)
    
    reader2.borrow_item(book1)

    reader1.display_info()
    reader2.display_info()

    reader1.return_item(book1)
    reader2.borrow_item(book1)
    
    reader1.display_info()
    reader2.display_info()