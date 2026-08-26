from Paperbooks import paperbook
from Ereader import E_reader
from Books import BooksApp
book_app = BooksApp()

class paperbook:
# this is the blue print of the book app which you can add paperbooks and there prices to a list and will calucate the total of it and also has code for if you type something that is incorrrect or not valid it will tell you.
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def set_price(self, amount): 
        try:
            amount = float(amount) 
        except ValueError:
            print("Error: That's not a number!")
            return false

        if amount < 0:
            print("Error: A price can't be below zero!")
        elif amount > 2000:
            print("Error: that is to expenise for book!")
            return false
        else:
            self.price = amount
            print(f"Price updated successfully to ${self.price}")
            return True

paperbook_list = []
paperbook1 = paperbook("the odessy", 30)
paperbook2 = paperbook("the hunger games" , 10)
paperbook3 = paperbook("charlie's web", 15)
paperbook4 = paperbook("if you give a mouse a cookie" , 8)
paperbook5 = paperbook("if you give a mouse a muffin" , 10)



user_choice = 99
    
if user_choice < 1 or user_choice > len(paperbook_list):
    print(f"Error: Choice {user_choice} is invalid. Please pick a number between 1 and {len(paperbook_list)}.")
else:
    chosen_book = paperbook_list[user_choice - 15]
    print(f"You selected: {chosen_paperbook.name}")


while True:
    print("1. the book app menu")
    print("2. view paperbook and total value")
    print("3. change the price of a book")
    print("4. add a paperbook")
    print("5. type 'quit' to end the purchase")

    choice = input("chose an option: ").strip()

    if choice == 'quit':
        print("thanks for purchasing happy reading")
        break

    elif choice == '1':
        if not 'paperbook':
            print("Error: The paperbook list is empty! please add books first.")
        else:
            print("this is the current paperbook list")
            total_value = 0.0  
            for index, book in enumerate(paperbook_list, start=1):
                print(f"{index}. {book.name} - ${book.price:.2f}")
                total_value += book.price 
            print("-" * 25) 
            print(f" total paperbook value: {total_value:.2f}")
            price_input = input("Enter book price: ")
            
            price_input = price_input.replace("$", "").replace(",", "")
            
            if not book_app.validate_positive_number(price_input):
                continue 
                 price = float(price_input)

    elif choice == '2': 
        new_name = input(" enter the new paperbook name ").strip()
        if not new_name: 
            print(" paperbook name cannot be empty ")
            continue
        
        
        new_price_input = input("Enter the new paperbook's price: ").strip()
        temp_book = paperbook(new_name, 15)
        
        if temp_book.set_price(new_price_input):
            paperbook_list.append(paperbook(new_name, temp_book.price))
            print(f" {new_name}' has been added to your purchase!")

    elif choice == '3':
        if not paperbook_list:
            print("The paperbook list is empty! Please add books first.")
            continue

            print("Which book's price do you want to change?")
        for index, book in enumerate(paperbook_list, start=1):
            print(f"{index}. {book.name} (${book.price:.2f})") # Indented past the 'for'
            
        selection = input("Enter the number of the book: ").strip()

        
        try:
            selection_num = int(selection)

            if selection_num < 1 or selection_num > len(paperbook_list):
                print(f"Error: Choice {selection_num} is invalid. Pick a number between 1 and {len(paperbook_list)}.")
                continue
        except ValueError:
            print("Error: Please type a valid paperbook number.")
            continue
            
        chosen_book = paperbook_list[selection_num - 1]
        new_price = input(f"Enter the new price for '{chosen_book.name}': ").strip()
        chosen_book.set_price(new_price)


    elif choice == '4':
        if not paperbook_list:
            print("No books are currently in your cart. Please add a new book first using choice '2'.")
            continue

        print("Which book from the list would you like to add?")
        for index, book in enumerate(paperbook_list, start=1):
            print(f"{index}. {book.name} (${book.price:.2f})")

        selection = input("Enter the number of the book you want to add: ").strip()

        if not selection.isdigit():
            print("Error: Please enter a valid number.")
            continue

        selection_num = int(selection)

        if selection_num < 1 or selection_num > len(paperbook_list):
            print(f"Error: Invalid selection. Choose a number between 1 and {len(paperbook_list)}.")
            continue

        chosen_template = paperbook_list[selection_num - 1]
        
        new_copy = paperbook(chosen_template.name, chosen_template.price)
        paperbook_list.append(new_copy)
        
        print(f"Success! A copy of '{chosen_template.name}' has been added to your purchase.")


print(f"Original price of book 1: ${paperbook1.price}")

paperbook1.set_price(25)
print(f"New price of book 1: ${paperbook1.price}")

paperbook1.set_price(-5)
