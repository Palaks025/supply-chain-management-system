class Supplier:
    def __init__(self, supplier_id, name, contact):
        self.supplier_id = supplier_id
        self.name = name
        self.contact = contact

    def display_info(self):
        print(f"Supplier ID: {self.supplier_id}, Name: {self.name}, Contact: {self.contact}")


class Product:
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def add_stock(self, amount):
        self.quantity += amount
        print(f"Added {amount} units to {self.name}. Total stock: {self.quantity}")

    def reduce_stock(self, amount):
        if amount > self.quantity:
            print(f"Not enough stock for {self.name}. Available: {self.quantity}")
            return False
        else:
            self.quantity -= amount
            print(f"Reduced {amount} units from {self.name}. Remaining stock: {self.quantity}")
            return True

    def display_info(self):
        print(f"Product ID: {self.product_id}, Name: {self.name}, Price: {self.price}, Quantity: {self.quantity}")


class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self, product):
        self.products[product.product_id] = product
        print(f"Product '{product.name}' added to inventory.")

    def get_product(self, product_id):
        return self.products.get(product_id, None)

    def display_inventory(self):
        print("\nInventory:")
        for product in self.products.values():
            product.display_info()


class Order:
    def __init__(self, order_id, customer_name):
        self.order_id = order_id
        self.customer_name = customer_name
        self.items = []

    def add_item(self, product, quantity):
        self.items.append((product, quantity))

    def process_order(self, inventory):
        print(f"\nProcessing order {self.order_id} for {self.customer_name}")
        total_cost = 0
        for product, quantity in self.items:
            if inventory.get_product(product.product_id):
                if product.reduce_stock(quantity):
                    total_cost += product.price * quantity
            else:
                print(f"Product {product.name} not found in inventory.")
        print(f"Total cost of order: {total_cost}")


class SupplyChainManagementSystem:
    def __init__(self):
        self.suppliers = {}
        self.inventory = Inventory()
        self.orders = {}

    def add_supplier(self):
        supplier_id = input("Enter Supplier ID: ")
        name = input("Enter Supplier Name: ")
        contact = input("Enter Supplier Contact: ")
        supplier = Supplier(supplier_id, name, contact)
        self.suppliers[supplier_id] = supplier
        print(f"Supplier '{name}' added successfully.")

    def add_product_to_inventory(self):
        product_id = input("Enter Product ID: ")
        name = input("Enter Product Name: ")
        price = float(input("Enter Product Price: "))
        quantity = int(input("Enter Product Quantity: "))
        product = Product(product_id, name, price, quantity)
        self.inventory.add_product(product)

    def create_order(self):
        order_id = input("Enter Order ID: ")
        customer_name = input("Enter Customer Name: ")
        order = Order(order_id, customer_name)
        while True:
            product_id = input("Enter Product ID to add to order (or 'done' to finish): ")
            if product_id.lower() == 'done':
                break
            product = self.inventory.get_product(product_id)
            if product:
                quantity = int(input(f"Enter quantity for {product.name}: "))
                order.add_item(product, quantity)
            else:
                print("Product not found in inventory.")
        self.orders[order_id] = order
        order.process_order(self.inventory)

    def display_suppliers(self):
        print("\nSuppliers:")
        for supplier in self.suppliers.values():
            supplier.display_info()

    def display_inventory(self):
        self.inventory.display_inventory()

    def display_orders(self):
        print("\nOrders:")
        for order in self.orders.values():
            print(f"Order ID: {order.order_id}, Customer: {order.customer_name}")

    def run(self):
        while True:
            print("\n--- Supply Chain Management System ---")
            print("1. Add Supplier")
            print("2. Add Product to Inventory")
            print("3. Create Order")
            print("4. View Suppliers")
            print("5. View Inventory")
            print("6. View Orders")
            print("7. Exit")
            choice = input("Enter your choice: ")
            if choice == '1':
                self.add_supplier()
            elif choice == '2':
                self.add_product_to_inventory()
            elif choice == '3':
                self.create_order()
            elif choice == '4':
                self.display_suppliers()
            elif choice == '5':
                self.display_inventory()
            elif choice == '6':
                self.display_orders()
            elif choice == '7':
                print("Exiting the system. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")


# Run the system
if __name__ == "__main__":
    scm_system = SupplyChainManagementSystem()
    scm_system.run()
