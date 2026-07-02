# Base Class
class Shopping:
    def __init__(self):
        self.__cart = {}
        self.__wishlist = []

    # Add to Cart
    def add_to_cart(self, product, price, qty):
        self.__cart[product] = [price, qty]
        print(product, "added to cart.")

    # Add to Wishlist
    def add_to_wishlist(self, product):
        if product not in self.__wishlist:
            self.__wishlist.append(product)
            print(product, "added to wishlist.")
        else:
            print("Already in wishlist.")

    # Remove from Cart
    def remove_cart(self, product):
        if product in self.__cart:
            del self.__cart[product]
            print(product, "removed from cart.")
        else:
            print("Product not found.")

    # Remove from Wishlist
    def remove_wishlist(self, product):
        if product in self.__wishlist:
            self.__wishlist.remove(product)
            print(product, "removed from wishlist.")
        else:
            print("Product not found.")

    # View Cart
    def view_cart(self):
        if not self.__cart:
            print("Cart is empty.")
        else:
            total = 0
            print("\n------ CART ------")
            for product, details in self.__cart.items():
                price, qty = details
                amount = price * qty
                total += amount
                print(f"{product} - Price: ₹{price}, Qty: {qty}, Amount: ₹{amount}")
            print("Total Amount = ₹", total)

    # View Wishlist
    def view_wishlist(self):
        if not self.__wishlist:
            print("Wishlist is empty.")
        else:
            print("\n------ WISHLIST ------")
            for product in self.__wishlist:
                print(product)


# Inheritance
class OnlineShopping(Shopping):

    def menu(self):
        while True:
            print("\n===== ONLINE SHOPPING =====")
            print("1. Add to Cart")
            print("2. Add to Wishlist")
            print("3. Remove from Cart")
            print("4. Remove from Wishlist")
            print("5. View Cart")
            print("6. View Wishlist")
            print("7. Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                product = input("Enter Product Name: ")
                price = int(input("Enter Product Price: "))
                qty = int(input("Enter Quantity: "))
                self.add_to_cart(product, price, qty)

            elif choice == 2:
                product = input("Enter Product Name: ")
                self.add_to_wishlist(product)

            elif choice == 3:
                product = input("Enter Product Name to Remove: ")
                self.remove_cart(product)

            elif choice == 4:
                product = input("Enter Product Name to Remove: ")
                self.remove_wishlist(product)

            elif choice == 5:
                self.view_cart()

            elif choice == 6:
                self.view_wishlist()

            elif choice == 7:
                print("Thank You for Shopping!")
                break

            else:
                print("Invalid Choice!")

obj = OnlineShopping()
obj.menu()
