class paperbook:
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

if not paperbook_list:
    print("Error: The book list is empty! Add some books first.")
else:

    user_choice = 99
    
    if user_choice < 1 or user_choice > len(paperbook_list):
        print(f"Error: Choice {user_choice} is invalid. Please pick a number between 1 and {len(paperbook_list)}.")
    else:
        chosen_book = paperbook_list[user_choice - 1]
        print(f"You selected: {chosen_paperbook.name}")

paperbook1 = paperbook("the odessy", 30)
paperbook2 = paperbook("the hunger games" , 10)
paperbook3 = paperbook("charlie's web", 15)
paperbook4 = paperbook("if you give a mouse a cookie" , 8)
paperbook5 = paperbook("if you give a mouse a muffin" , 10)

while True:
    print(" the book app menu")
    print("view paperbook and total value")
    print("add a paperbook")
    print("add more paperbook")
    print("type 'quit' to end the purchase")

    choice = input("Choose an option: ").strip().lower()

    if choice == 'quit':
        print("thanks for purchasing happy reading")
        break



print(f"Original price of book 1: ${paperbook1.price}")

paperbook1.set_price(25)
print(f"New price of book 1: ${paperbook1.price}")

paperbook1.set_price(-5)

