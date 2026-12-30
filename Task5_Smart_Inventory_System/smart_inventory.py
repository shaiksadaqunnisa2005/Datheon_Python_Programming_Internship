
from abc import ABC, abstractmethod


# Abstract Base Class
class LibraryItem(ABC):
    def __init__(self, item_id, title):
        self.__item_id = item_id
        self.__title = title

    @property
    def item_id(self):
        return self.__item_id

    @property
    def title(self):
        return self.__title

    @abstractmethod
    def display_details(self):
        pass

    def __str__(self):
        return f"Item ID: {self.__item_id}, Title: {self.__title}"

    def __repr__(self):
        return f"{self.__class__.__name__}({self.__item_id!r}, {self.__title!r})"

    def __eq__(self, other):
        if isinstance(other, LibraryItem):
            return self.__item_id == other.__item_id
        return False

    def __len__(self):
        return len(self.__title)


# Derived Class: Book
class Book(LibraryItem):
    def __init__(self, item_id, title, author, pages):
        super().__init__(item_id, title)
        self.author = author
        self.pages = pages

    def display_details(self):
        print("\n--- Book Details ---")
        print(self)
        print("Author:", self.author)
        print("Pages:", self.pages)


# Derived Class: Magazine
class Magazine(LibraryItem):
    def __init__(self, item_id, title, issue_number, publisher):
        super().__init__(item_id, title)
        self.issue_number = issue_number
        self.publisher = publisher

    def display_details(self):
        print("\n--- Magazine Details ---")
        print(self)
        print("Issue Number:", self.issue_number)
        print("Publisher:", self.publisher)


# Derived Class: DigitalMedia
class DigitalMedia(LibraryItem):
    def __init__(self, item_id, title, file_format, file_size):
        super().__init__(item_id, title)
        self.file_format = file_format
        self.file_size = file_size

    def display_details(self):
        print("\n--- Digital Media Details ---")
        print(self)
        print("File Format:", self.file_format)
        print("File Size:", self.file_size, "MB")


# Inventory Management System
class InventorySystem:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        if any(existing.item_id == item.item_id for existing in self.items):
            print("Error: An item with this ID already exists.")
            return

        self.items.append(item)
        print("Item added successfully!")

    def view_items(self):
        if not self.items:
            print("Inventory is empty.")
            return

        print("\n========== INVENTORY ==========")
        for item in self.items:
            item.display_details()

    def search_item(self, item_id):
        for item in self.items:
            if item.item_id == item_id:
                item.display_details()
                return

        print("Item not found.")

    def remove_item(self, item_id):
        for item in self.items:
            if item.item_id == item_id:
                self.items.remove(item)
                print("Item removed successfully!")
                return

        print("Item not found.")

    def show_summary(self):
        print("\n========== INVENTORY SUMMARY ==========")
        print("Total items:", len(self.items))

        for item_type in (Book, Magazine, DigitalMedia):
            count = sum(isinstance(item, item_type) for item in self.items)
            print(f"{item_type.__name__}: {count}")


# Main Program
def main():
    inventory = InventorySystem()

    while True:
        print("\n===================================")
        print("   SMART INVENTORY & ASSET SYSTEM")
        print("===================================")
        print("1. Add Book")
        print("2. Add Magazine")
        print("3. Add Digital Media")
        print("4. View All Items")
        print("5. Search Item")
        print("6. Remove Item")
        print("7. Inventory Summary")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                item_id = input("Enter Book ID: ").strip()
                title = input("Enter Book Title: ").strip()
                author = input("Enter Author: ").strip()
                pages = int(input("Enter Number of Pages: "))

                if not item_id or not title or not author or pages <= 0:
                    print("Please enter valid book details.")
                    continue

                inventory.add_item(Book(item_id, title, author, pages))

            elif choice == "2":
                item_id = input("Enter Magazine ID: ").strip()
                title = input("Enter Magazine Title: ").strip()
                issue = input("Enter Issue Number: ").strip()
                publisher = input("Enter Publisher: ").strip()

                if not all([item_id, title, issue, publisher]):
                    print("Please enter all magazine details.")
                    continue

                inventory.add_item(
                    Magazine(item_id, title, issue, publisher)
                )

            elif choice == "3":
                item_id = input("Enter Digital Media ID: ").strip()
                title = input("Enter Media Title: ").strip()
                file_format = input("Enter File Format: ").strip()
                file_size = float(input("Enter File Size in MB: "))

                if not item_id or not title or not file_format or file_size <= 0:
                    print("Please enter valid digital media details.")
                    continue

                inventory.add_item(
                    DigitalMedia(item_id, title, file_format, file_size)
                )

            elif choice == "4":
                inventory.view_items()

            elif choice == "5":
                item_id = input("Enter Item ID to search: ").strip()
                inventory.search_item(item_id)

            elif choice == "6":
                item_id = input("Enter Item ID to remove: ").strip()
                inventory.remove_item(item_id)

            elif choice == "7":
                inventory.show_summary()

            elif choice == "8":
                print("Thank you for using Smart Inventory System!")
                break

            else:
                print("Invalid choice. Please select 1 to 8.")

        except ValueError:
            print("Invalid input. Please enter the correct data type.")

        except (EOFError, KeyboardInterrupt):
            print("\nProgram stopped.")
            break


if __name__ == "__main__":
    main()
