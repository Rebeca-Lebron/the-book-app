class paperbook:
    #this is kind 1 of the book app it adds an extra step of the blue print where you can add how many pages you have read on your paperbook and give you the progress of it. it will ask you how many pages is in the book will give you a toatl att the end.
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def set_price(self, price_input):
        try:
            self.price = float(price_input)
            return True
        except ValueError:
            return False


class page_reader(paperbook):
    def __init__(self, name, price, total_pages):
        super().__init__(name, price)
    
        self.total_pages = int(total_pages)
        self.pages_read = 0

    def read_pages(self, pages):
        try:
            pages_to_add = int(pages)
            if pages_to_add < 0:
                print("Error: You cannot read a negative number of pages.")
                return False
                
            if self.pages_read + pages_to_add > self.total_pages:
                print(f"Error: Cannot exceed the book's total limit of {self.total_pages} pages!")
                print(f"You have already read {self.pages_read} pages.")
                return False
                
            self.pages_read += pages_to_add
            print(f"Progress Updated for '{self.name}':")
            print(f"You just read {pages_to_add} pages.")
            print(f"Total pages read so far: {self.pages_read} out of {self.total_pages}.")
            
            if self.pages_read == self.total_pages:
                print(f"Congrates! on finishing another well read book!")
            return True
            
        except ValueError:
            print("Error: Please enter a whole number for pages read.")
            return False
