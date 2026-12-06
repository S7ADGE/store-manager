from models.manager import Manager
from models.product import Product
from store import Store
from cli.utils import ask_until_valid


manager = Manager("admin", "1234")


def manager_login() -> bool:
    """Ask for credentials and return True if they are correct."""
    print("\n--------------------------------")
    print("🔐 Store Manager Login")
    print("--------------------------------")
    choice = ""
    
    while choice != "r":
        username = input("Username: ").strip()
        password = input("Password: ").strip()

        if manager.authenticate(username, password):
            print("\n✅ Login successful! Welcome, Manager.\n")
            return True

        else:
            print("\n\t❌ Login failed!")
            choice = input("Press 'enter' to try again or press 'r' to return main menu: ").strip().lower()
            print()

    return False


def add_products(store: Store) -> None:
    """Let the manager add products until they type 'done'."""
    print("--------------------------------")
    print("📦 Add Products")
    print("--------------------------------")

    while True:

        while True:
            name = input("Enter product name (or 'done' to finish): ").strip()
                
            if name.lower() == "done":
                print("Returning to main menu...\n")
                return

            try:
                Product.validate_name(name)

                if store.find_product(name) is not None:
                    raise ValueError("Product already exists.")

                break

            except ValueError as error:
                print(f"\n\t\t❌ Invalid input: {error}\n")

        price = ask_until_valid("Enter product price: ", float, Product.validate_price)
        stock = ask_until_valid("Enter product stock quantity: ", int, Product.validate_stock)
        product = store.add_product(name, price, stock)
        print(f"✅ Product added: {product}\n")
