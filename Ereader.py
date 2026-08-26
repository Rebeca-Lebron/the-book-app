class paperbook:
    # this is kind 2 of the book app there is a list of e-readers that I already owned and there is a wishlist of them and you can add e-readers that you already own or want and want to put in your wishlist and it will give you a report when your done playing with it.
    def __init__(self, name, price):
        self.name = name
        self.price = price

class E_reader(paperbook):
    def __init__(self, name, device_price, ownership_status):
        super().__init__(name, device_price)
        self.ownership_status = ownership_status  
    
    def display_progress(self):
        status_marker = "[Owned]" if self.ownership_status == "Owned" else " [Wishlist]"
        print(f"{status_marker} {self.name} — Market Value: ${self.price:.2f}")

device1 = E_reader("Amazon Kindle Basic", 149.00, "Owned")
device2 = E_reader("Amazon Kindle Paperwhite", 199.99, "Owned")
device3 = E_reader("Bigme B6 Color eReader", 179.00, "Owned")
device4 = E_reader("Bigme B7 ePaper Tablet", 269.00, "Owned")
device5 = E_reader("Onyx BOOX Go Color 7 (Gen II)", 289.99, "Wishlist")
device6 = E_reader("Onyx BOOX Note Air C", 399.99, "Wishlist")
all_ereaders_list = [device1, device2, device3, device4, device5, device6]

print("=== MY CURRENTLY OWNED E_READERS ===")
for device in all_ereaders_list:
    if device.ownership_status == "Owned":
        device.display_progress()

print("=== MY E_READER PURCHASE WISHLIST ===")
for device in all_ereaders_list:
    if device.ownership_status == "Wishlist":
        device.display_progress()

choice == 