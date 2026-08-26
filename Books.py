class BooksApp:
    #the boss claass that manges all the componets of the book app it gives you a menu of what you can do on the book app how many pages you have read a report it and says error if you type something that doesn't go with the option.
    #
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_all_progress(self):
        if not self.books:
            print("No books or e-readers registered yet.")
            return

        print("\n=== BOOKS AND E-READERS REPORT ===")
        for book in self.books:
            book.display_progress()
book_app = BooksApp()

while True:
    print("\n===============================")
    print("      BOOK APP MENU        ")
    print("===============================")
    print("1. Add read_pages  (Kind 1)")
    print("2. Add E_reader wishlist and already owed list (Kind 2)")
    print("3. Run books Report")
    print("Type 'quit' or '4' to exit the app.")
    print("===============================\n")

    try:
        choice = input("Enter menu selection option: ").strip().lower()
    except (KeyboardInterrupt, SystemExit):
        print("\nForce close detected. Exiting cleanly...")
        break

   
    if choice in ['quit', '4',]:
        print("Thanks for exploring the book app! See you next time!")
        break

    elif choice == '1':
        print("--- Registering  page_reader ---")
        try:
            name = input("Enter paperbook title: ").strip()
            if not name:
                print("Error: Book title cannot be empty.")
                continue

            price_raw = input("Enter book retail price ($): ").strip()
            price = float(price_raw)

            pages_raw = input("Enter book total page count: ").strip()
            total_pages = int(pages_raw)

            from Paperbooks import page_reader
            new_kind1 = page_reader(name, price, total_pages)
            boss_manager.add_book(new_kind1)

        except ValueError:
            print("Error: Price and pages must be valid numerical configurations.")
        except Exception as e:
            print(f"Unexpected Error during runtime: {e}")

    elif choice == '2':
        print("--- Registering E_reader (E_Reader wishlist and already owed list) ---")
        try:
            name = input("Enter E_reader wishlist name or E_reader name that you already own: ").strip()
            if not name:
                print("Error: E_reader name needed.")
                continue

            device_name = input("Enter E_Reader Device Brand Name: ").strip()
            device_price = float(input("Enter E_Reader Retail Value ($): ").strip())

            from Ereader import E_reader
            new_kind2 = E_reader( device_name, device_price)
            book_app.add_book(new_kind2)

        except ValueError:
            print("Error: numbers please.")
        except Exception as e:
            print(f"Unexpected Error during runtime: {e}")

    elif choice == '3':
        print("=== BOOK REPORT ===")
        book_app.display_all_progress()
