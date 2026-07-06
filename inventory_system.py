class Product:
    def __init__(self, name, price, quantity):
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Product name cannot be empty.")
        if not isinstance(price, (int, float)):
            raise TypeError("Price must be a number.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if not isinstance(quantity, int):
            raise TypeError("Quantity must be an integer.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.name = name.strip()
        self.price = float(price)
        self.quantity = quantity
    def update_price(self, new_price):
        if not isinstance(new_price, (int, float)):
            raise TypeError("New price must be a number.")
        if new_price <= 0:
            raise ValueError("New price must be greater than zero.")
        self.price = float(new_price)

    def update_quantity(self, new_quantity):
        if not isinstance(new_quantity, int):
            raise TypeError("New quantity must be an integer.")
        if new_quantity < 0:
            raise ValueError("New quantity cannot be negative.")
        self.quantity = new_quantity

    def calculate_total_value(self):
        return self.price * self.quantity

    def __str__(self):
        return (
            f"Product: {self.name} | "
            f"Price: ${self.price:.2f} | "
            f"Quantity: {self.quantity} | "
            f"Total Value: ${self.calculate_total_value():.2f}"
        )

class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        if not isinstance(product, Product):
            raise TypeError("Only Product objects can be added.")
        self.products.append(product)

    def search_product(self, name):
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Search name cannot be empty.")
        for product in self.products:
            if product.name.lower() == name.strip().lower():
                return product
        raise LookupError("Product not found.")

    def calculate_inventory_value(self):
        total = 0
        for product in self.products:
            total += product.calculate_total_value()
        return total

    def list_products(self):
        if len(self.products) == 0:
            print("No products in inventory.")
        else:
            print("\n--- Product List ---")
            for product in self.products:
                print(product)
              
def main_menu(inventory):
    while True:
        print("\n===== Inventory Manin Menu =====")
        print("1. Add product")
        print("2. Search product")
        print("3. Update product price")
        print("4. Update product quantity")
        print("5. List all products")
        print("6. Calculate total inventory value")
        print("7. Exit")
        choice = input("Enter the number of your choice: ")

        try:

            if choice == "1":
                name = input("Enter product name: ")
                price = float(input("Enter product price: "))
                quantity = int(input("Enter product quantity: "))
                product = Product(name, price, quantity)
                inventory.add_product(product)
                print("Product added successfully.")
            elif choice == "2":
                name = input("Enter product name to search: ")
                product = inventory.search_product(name)
                print("\nProduct found:")
                print(product)
            elif choice == "3":
                name = input("Enter product name: ")
                product = inventory.search_product(name)
                new_price = float(input("Enter new price: "))
                product.update_price(new_price)
                print("Product price updated successfully.")
            elif choice == "4":
                name = input("Enter product name: ")
                product = inventory.search_product(name)
                new_quantity = int(input("Enter new quantity: "))
                product.update_quantity(new_quantity)
                print("Product quantity updated successfully.")
            elif choice == "5":
                inventory.list_products()
            elif choice == "6":
                total_value = inventory.calculate_inventory_value()
                print(f"Total inventory value: ${total_value:.2f}")
            elif choice == "7":
                print("Exiting Inventory System. Goodbye!")
                break
            else:
                print("Invalid choice. Please select a number from 1 to 7.")

        except ValueError as error:
            print(f"Input error: {error}")
        except TypeError as error:
            print(f"Type error: {error}")
        except LookupError as error:
            print(f"Search error: {error}")
        except Exception as error:
            print(f"Unexpected error: {error}")

if __name__ == "__main__":
    inventory = Inventory()
    main_menu(inventory)
